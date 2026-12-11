"""Números da tela Gráficos, calculados a partir da tabela events (não há coleta nova)."""
from datetime import timedelta

from .db import iso, parse_iso

# shortcut: Brasília fixo em UTC-3 (sem horário de verão desde 2019); usar zoneinfo se voltar.
BRT = timedelta(hours=-3)
REINICIO = ("auto_restart", "manual_restart")
CONTA = {"problem": "problemas", "server_offline": "quedas", "restart_ok": "ok",
         "restart_failed": "falhas", "restart_error": "erros", "restart_limit": "limite"}


_cache = {}


def cached(db, dias, now, ttl=60):
    """A tela atualiza a cada minuto; 30 dias custam ~4 s no CT, então guarda o resultado por ttl segundos."""
    hit = _cache.get(dias)
    if hit and (now - hit[0]).total_seconds() < ttl:
        return hit[1]
    r = compute(db, dias, now)
    _cache[dias] = (now, r)
    return r


def compute(db, dias, now):
    ini = now - timedelta(days=dias)
    # dias em Brasília, do mais antigo ao de hoje, todos presentes (zero quando nada aconteceu)
    hoje = (now + BRT).date()
    serie = {(hoje - timedelta(days=i)).isoformat(): {"problemas": 0, "reinicios": 0, "quedas": 0}
             for i in range(dias - 1, -1, -1)}
    por_hora = [0] * 24
    servers = {s["id"]: s for s in db.q("SELECT id,name,created_at,enabled FROM servers")}
    hot = {sid: {"id": sid, "name": s["name"], "ativo": bool(s["enabled"]), "problemas": 0, "reinicios": 0, "quedas": 0, "ok": 0,
                 "falhas": 0, "erros": 0, "limite": 0, "offline_s": 0.0} for sid, s in servers.items()}

    # estado online/offline de cada servidor no início do período (último evento antes dele)
    caiu = {}
    for r in db.q("""SELECT e.server_id, e.kind FROM events e JOIN
                     (SELECT MAX(id) m FROM events WHERE kind IN ('server_offline','server_online') AND ts<?
                      GROUP BY server_id) x ON e.id=x.m""", (iso(ini),)):
        if r["kind"] == "server_offline":
            caiu[r["server_id"]] = ini

    for e in db.q("SELECT ts, server_id, kind FROM events WHERE ts>=? ORDER BY ts, id", (iso(ini),)):
        k, sid, t = e["kind"], e["server_id"], parse_iso(e["ts"])
        h = hot.get(sid)
        local = t + BRT
        dia = serie.get(local.date().isoformat())
        if k in REINICIO:
            if dia: dia["reinicios"] += 1
            if h: h["reinicios"] += 1
        elif k in CONTA and h:
            h[CONTA[k]] += 1
        if k == "problem":
            por_hora[local.hour] += 1
            if dia: dia["problemas"] += 1
        elif k == "server_offline":
            if dia: dia["quedas"] += 1
            caiu.setdefault(sid, t)
        elif k == "server_online" and sid in caiu:
            if h: h["offline_s"] += (t - caiu[sid]).total_seconds()
            del caiu[sid]
    for sid, t in caiu.items():  # ainda offline agora
        if sid in hot:
            hot[sid]["offline_s"] += (now - t).total_seconds()

    for sid, h in hot.items():
        base = max(ini, parse_iso(servers[sid]["created_at"]) or ini)  # hotel cadastrado no meio do período
        janela = max((now - base).total_seconds(), 1)
        h["disponibilidade"] = round(100 * max(0.0, 1 - h["offline_s"] / janela), 2)
        h["horas_offline"] = round(h.pop("offline_s") / 3600, 1)

    lista = sorted(hot.values(), key=lambda h: h["name"])
    tot = {k: sum(h[k] for h in lista) for k in ("problemas", "reinicios", "quedas", "ok", "falhas", "erros", "limite")}
    ativos = [h for h in lista if h["ativo"]]  # desativado não puxa a média
    tot["disponibilidade"] = round(sum(h["disponibilidade"] for h in ativos) / len(ativos), 2) if ativos else None
    return {"dias": dias, "inicio": iso(ini), "fim": iso(now), "totais": tot,
            "serie": [{"dia": d, **v} for d, v in serie.items()], "por_hora": por_hora, "hoteis": lista}
