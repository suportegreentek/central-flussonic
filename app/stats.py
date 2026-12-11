"""Números da tela Gráficos, calculados a partir da tabela events (não há coleta nova)."""
from datetime import datetime, timedelta, timezone

from .db import iso, parse_iso

# shortcut: Brasília fixo em UTC-3 (sem horário de verão desde 2019); usar zoneinfo se voltar.
OFF = -3 * 3600
# período: (tamanho do balde em segundos, quantidade de baldes; None = desde o evento mais antigo guardado)
PERIODOS = {"1h": (60, 60), "24h": (1800, 48), "7d": (3600, 168), "30d": (21600, 120), "tudo": (86400, None)}
TTL = {"tudo": 300}  # "tudo" chega a 90 dias de eventos: guarda mais tempo
REINICIO = ("auto_restart", "manual_restart")
CONTA = {"problem": "problemas", "server_offline": "quedas", "restart_ok": "ok",
         "restart_failed": "falhas", "restart_error": "erros", "restart_limit": "limite"}
KINDS = tuple(CONTA) + REINICIO


_cache = {}


def cached(db, periodo, now, ttl=None):
    """A tela atualiza a cada minuto; períodos longos custam alguns segundos no CT, então guarda o resultado."""
    ttl = ttl or TTL.get(periodo, 60)
    hit = _cache.get(periodo)
    if hit and (now - hit[0]).total_seconds() < ttl:
        return hit[1]
    r = compute(db, periodo, now)
    _cache[periodo] = (now, r)
    return r


def compute(db, periodo, now):
    passo, n = PERIODOS[periodo]
    agora = int(now.timestamp()) + OFF          # segundos no relógio de Brasília
    ult = agora // passo * passo                # início do balde atual (parcial)
    desde = retencao = None
    if n is None:                               # "tudo": do primeiro evento ainda guardado até agora
        retencao = db.get_settings()["events_retention_days"]
        lim = now - timedelta(days=retencao)
        m = db.q("SELECT MIN(ts) m FROM events")[0]["m"]
        desde = max(lim, parse_iso(m)) if m else now
        n = (ult - (int(desde.timestamp()) + OFF) // passo * passo) // passo + 1
    ini_e = ult - (n - 1) * passo - OFF         # início do 1º balde, em epoch UTC
    ini = datetime.fromtimestamp(ini_e, timezone.utc)
    dur = [passo] * (n - 1) + [max(agora - ult, 1)]
    baldes = [datetime.fromtimestamp(ini_e + i * passo + OFF, timezone.utc).strftime("%Y-%m-%dT%H:%M") for i in range(n)]

    serie = [{"problemas": 0, "reinicios": 0, "quedas": 0, "offline": 0.0} for _ in range(n)]
    servers = {s["id"]: s for s in db.q("SELECT id,name,created_at,enabled FROM servers")}
    hot = {sid: {"id": sid, "name": s["name"], "ativo": bool(s["enabled"]), "problemas": 0, "reinicios": 0, "quedas": 0,
                 "ok": 0, "falhas": 0, "erros": 0, "limite": 0, "hp": [0] * n, "off": [0.0] * n}
           for sid, s in servers.items()}

    # contagens por servidor, tipo e balde: agrupadas no SQLite (rápido mesmo com 90 dias)
    marcas = ",".join("?" * len(KINDS))
    for r in db.q(f"""SELECT server_id sid, kind, (CAST(strftime('%s',ts) AS INTEGER) - ?) / ? b, COUNT(*) c
                      FROM events WHERE ts >= ? AND kind IN ({marcas}) GROUP BY sid, kind, b""",
                  (ini_e, passo, iso(ini), *KINDS)):
        k, c, b, h = r["kind"], r["c"], r["b"], hot.get(r["sid"])
        if not 0 <= b < n:
            continue
        if k in REINICIO:
            serie[b]["reinicios"] += c
            if h: h["reinicios"] += c
        else:
            if h: h[CONTA[k]] += c
            if k == "problem":
                serie[b]["problemas"] += c
                if h: h["hp"][b] += c
            elif k == "server_offline":
                serie[b]["quedas"] += c
    por_hora = [0] * 24
    for r in db.q("""SELECT CAST(strftime('%H', ts, '-3 hours') AS INTEGER) h, COUNT(*) c FROM events
                     WHERE ts >= ? AND kind = 'problem' GROUP BY h""", (iso(ini),)):
        por_hora[r["h"]] = r["c"]

    def espalha(sid, a, b):  # soma segundos offline de [a, b) nos baldes do servidor
        h = hot.get(sid)
        a, b = int(a.timestamp()), int(b.timestamp())
        while h and a < b:
            i = (a - ini_e) // passo
            fim = min(b, ini_e + (i + 1) * passo)
            if 0 <= i < n:
                h["off"][i] += fim - a
            a = fim

    # estado online/offline de cada servidor no início do período (último evento antes dele)
    caiu = {}
    for r in db.q("""SELECT e.server_id, e.kind FROM events e JOIN
                     (SELECT MAX(id) m FROM events WHERE kind IN ('server_offline','server_online') AND ts<?
                      GROUP BY server_id) x ON e.id=x.m""", (iso(ini),)):
        if r["kind"] == "server_offline":
            caiu[r["server_id"]] = ini
    for e in db.q("""SELECT ts, server_id, kind FROM events WHERE ts>=? AND kind IN ('server_offline','server_online')
                     ORDER BY ts, id""", (iso(ini),)):
        sid, t = e["server_id"], parse_iso(e["ts"])
        if e["kind"] == "server_offline":
            caiu.setdefault(sid, t)
        elif sid in caiu:
            espalha(sid, caiu.pop(sid), t)
    for sid, t in caiu.items():  # ainda offline agora
        espalha(sid, t, now)

    for sid, h in hot.items():
        base = max(ini, desde or ini, parse_iso(servers[sid]["created_at"]) or ini)  # hotel cadastrado no meio do período
        janela = max((now - base).total_seconds(), 1)
        off_s = sum(h["off"])
        h["disponibilidade"] = round(100 * max(0.0, 1 - off_s / janela), 2)
        h["horas_offline"] = round(off_s / 3600, 1)
        h["ini"] = max(0, (int(base.timestamp()) - ini_e) // passo)  # 1º ponto monitorado (antes: sem dados)
        h["off"] = [round(min(1.0, s / dur[i]), 2) for i, s in enumerate(h["off"])]  # fração do balde offline
        if h["ativo"]:
            for i, f in enumerate(h["off"]):
                serie[i]["offline"] += f
    for s in serie:
        s["offline"] = round(s["offline"], 2)  # média de hotéis ativos offline no balde

    lista = sorted(hot.values(), key=lambda h: h["name"])
    tot = {k: sum(h[k] for h in lista) for k in ("problemas", "reinicios", "quedas", "ok", "falhas", "erros", "limite")}
    ativos = [h for h in lista if h["ativo"]]  # desativado não puxa a média
    tot["disponibilidade"] = round(sum(h["disponibilidade"] for h in ativos) / len(ativos), 2) if ativos else None
    return {"periodo": periodo, "passo": passo, "inicio": iso(max(ini, desde or ini)), "fim": iso(now), "retencao": retencao, "totais": tot,
            "baldes": baldes, "serie": serie, "por_hora": por_hora, "hoteis": lista}
