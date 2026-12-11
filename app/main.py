import asyncio, base64, json, logging, secrets
from urllib.parse import quote

import httpx
from contextlib import asynccontextmanager
from typing import Optional

from fastapi import Depends, FastAPI, HTTPException, Query, Request
from fastapi.responses import FileResponse, JSONResponse, Response
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from . import config
from .adapters.base import AdapterError, build_for_server
from .crypto import decrypt_obj, encrypt_obj
from .db import DB, iso, utcnow
from . import importer
from .monitor import Monitor, evaluate
from .version import VERSAO
from .notify import CHANNEL_TYPES, Notifier
from . import ssh as sshm, endpoint, stats

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(name)s %(levelname)s %(message)s")
logging.getLogger("httpx").setLevel(logging.WARNING)  # URLs/headers fora do log

db = DB()
notifier = Notifier(db)
monitor = Monitor(db, notifier)
security = HTTPBasic(auto_error=False)


def require_auth(cred: Optional[HTTPBasicCredentials] = Depends(security)):
    if not config.ADMIN_PASSWORD:
        return
    ok = cred and secrets.compare_digest(cred.username, config.ADMIN_USER) and \
        secrets.compare_digest(cred.password, config.ADMIN_PASSWORD)
    if not ok:
        raise HTTPException(401, "não autorizado", headers={"WWW-Authenticate": "Basic"})


@asynccontextmanager
async def lifespan(app):
    task = asyncio.create_task(monitor.run())
    yield
    monitor.stop()
    await task

app = FastAPI(title="Greentek Central de Monitoramento", version=VERSAO, lifespan=lifespan)


@app.middleware("http")
async def cabecalho_versao(request, call_next):
    resp = await call_next(request)
    resp.headers["X-Greentek-Versao"] = VERSAO
    return resp
api = FastAPI(dependencies=[Depends(require_auth)])  # montado em /api; protegido se CENTRAL_ADMIN_PASSWORD definido


class ServerIn(BaseModel):
    name: str
    base_url: Optional[str] = None      # compatibilidade: URL completa (use host/porta/protocolo)
    scheme: Optional[str] = None        # http | https
    host: Optional[str] = None          # IP ou nome do servidor
    port: Optional[int] = None          # porta da API HTTP (vazio = padrão do protocolo)
    auth_type: str = "basic"            # basic | bearer | none
    username: Optional[str] = None
    password: Optional[str] = None      # senha ou token (bearer); omitido na edição = manter
    verify_tls: bool = True
    adapter: str = "auto"               # auto | v3 | legacy
    tags: dict = {}
    enabled: bool = True
    auto_restart: bool = False
    ssh_port: Optional[int] = None      # omitido na edição = manter; vazio/null enviado = usar o padrão
    ssh_user: Optional[str] = None      # idem ("" = voltar a usar o SSH padrão)
    ssh_password: Optional[str] = None  # omitido/vazio = manter a atual


def public(s, dflt=None):
    s = dict(s)
    s.pop("credentials_enc", None)
    enc = s.pop("ssh_pass_enc", None)
    s["has_ssh_password"] = bool(enc)
    s["ssh_efetivo"] = sshm.configured({**s, "ssh_pass_enc": enc}, dflt or sshm.get_default(db))
    s["tags"] = json.loads(s["tags"] or "{}")
    return s


def _creds(body: ServerIn, old=None):
    cur = decrypt_obj(old["credentials_enc"]) if old and old.get("credentials_enc") else {}
    if body.auth_type == "bearer":
        if body.password:
            cur = {"token": body.password}
    elif body.auth_type == "basic":
        cur = {"username": body.username if body.username is not None else cur.get("username", ""),
               "password": body.password if body.password else cur.get("password", "")}
    else:
        cur = {}
    return encrypt_obj(cur)


def _ssh_fields(b: ServerIn, old=None):
    """(porta, usuário, senha criptografada) a gravar. Campos omitidos mantêm o valor atual."""
    sent = getattr(b, "model_fields_set", None) or b.__fields_set__
    port = old["ssh_port"] if old else None
    user = old["ssh_user"] if old else None
    enc = old["ssh_pass_enc"] if old else None
    if "ssh_port" in sent:
        port = b.ssh_port or None
        if port is not None and not 1 <= port <= 65535:
            raise HTTPException(422, "porta SSH inválida (1 a 65535)")
    if "ssh_user" in sent:
        user = (b.ssh_user or "").strip() or None
        if user is None:
            enc = None   # sem usuário próprio = volta ao padrão (a senha própria deixa de valer)
    if b.ssh_password:
        enc = encrypt_obj({"password": b.ssh_password})
    if user and not enc:
        raise HTTPException(422, "informe também a senha SSH deste servidor (ou deixe o usuário em branco para usar o padrão)")
    return port, user, enc


def _endpoint(b: ServerIn, old=None):
    """(protocolo, host, porta, base_url) a gravar. Na edição, o que não vier mantém o valor atual."""
    host, base, scheme, port = b.host, b.base_url, b.scheme, b.port
    if old and not host and not base:
        host, port, scheme = old["host"], port if port is not None else old["port"], scheme or old["scheme"]
    try:
        return endpoint.resolve(host, port, scheme, base)
    except ValueError as e:
        raise HTTPException(422, str(e))


def _validate(b: ServerIn):
    if b.auth_type not in ("basic", "bearer", "none") or b.adapter not in ("auto", "v3", "legacy"):
        raise HTTPException(422, "auth_type/adapter inválido")


def _server(sid):
    s = db.one("SELECT * FROM servers WHERE id=?", (sid,))
    if not s:
        raise HTTPException(404, "servidor não encontrado")
    return s


@api.get("/servers")
def list_servers():
    d = sshm.get_default(db)
    return [public(s, d) for s in db.q("SELECT * FROM servers ORDER BY name")]


class ImportIn(BaseModel):
    csv: str
    default_username: Optional[str] = None
    default_password: Optional[str] = None
    dry_run: bool = True             # True = só verifica; False = importa de fato


@api.get("/servers/import-modelo")
def import_modelo():
    return Response("\ufeff" + importer.MODELO, media_type="text/csv; charset=utf-8",
                    headers={"Content-Disposition": 'attachment; filename="modelo-hoteis.csv"'})


@api.post("/servers/import")
def import_servers(b: ImportIn):
    rows, err = importer.parse(b.csv, b.default_username, b.default_password)
    if err:
        raise HTTPException(422, err)
    have_names = {r["name"].lower() for r in db.q("SELECT name FROM servers")}
    have_urls = {r["base_url"].lower() for r in db.q("SELECT base_url FROM servers")}
    linhas, imported = [], 0
    for r in rows:
        status, msg = "ok", ("será importado" if b.dry_run else "importado")
        if r["erro"]:
            status, msg = "erro", r["erro"]
        elif r["name"].lower() in have_names or r["base_url"].lower() in have_urls:
            status, msg = "duplicado", "já cadastrado (mesmo nome ou endereço); ignorado"
        elif not b.dry_run:
            body = ServerIn(name=r["name"], host=r["host"], port=r["port"], scheme=r["scheme"], username=r["username"], password=r["password"],
                            adapter=r["adapter"], auto_restart=r["auto_restart"],
                            ssh_port=r["ssh_port"], ssh_user=r["ssh_user"], ssh_password=r["ssh_password"],
                            tags={"cidade": r["cidade"]} if r["cidade"] else {})
            sp, su, se = _ssh_fields(body)
            esq, host, porta, base = _endpoint(body)
            sid = db.x("INSERT INTO servers(name,base_url,auth_type,credentials_enc,verify_tls,adapter,tags,enabled,auto_restart,created_at,"
                       "ssh_port,ssh_user,ssh_pass_enc,scheme,host,port) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                       (body.name, base, "basic", _creds(body), 1, body.adapter, json.dumps(body.tags), 1,
                        int(body.auto_restart), iso(utcnow()), sp, su, se, esq, host, porta))
            db.add_event("info", "server_added", "Servidor cadastrado (importação)", _server(sid))
            imported += 1
        if status == "ok":
            have_names.add(r["name"].lower()); have_urls.add(r["base_url"].lower())
        linhas.append({"line": r["line"], "name": r["name"], "url": r["base_url"] or "", "host": r["host"], "port": r["port"], "scheme": r["scheme"], "status": status, "message": msg})
    cont = lambda s: sum(1 for x in linhas if x["status"] == s)
    return {"dry_run": b.dry_run, "total": len(linhas), "validos": cont("ok"), "duplicados": cont("duplicado"),
            "erros": cont("erro"), "importados": imported, "linhas": linhas}


@api.post("/servers", status_code=201)
def add_server(b: ServerIn):
    _validate(b)
    sp, su, se = _ssh_fields(b)
    esq, host, porta, base = _endpoint(b)
    sid = db.x("INSERT INTO servers(name,base_url,auth_type,credentials_enc,verify_tls,adapter,tags,enabled,auto_restart,created_at,"
               "ssh_port,ssh_user,ssh_pass_enc,scheme,host,port) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
               (b.name, base, b.auth_type, _creds(b), int(b.verify_tls), b.adapter, json.dumps(b.tags),
                int(b.enabled), int(b.auto_restart), iso(utcnow()), sp, su, se, esq, host, porta))
    db.add_event("info", "server_added", "Servidor cadastrado", _server(sid))
    return public(_server(sid))


@api.put("/servers/{sid}")
def edit_server(sid: int, b: ServerIn):
    old = _server(sid)
    _validate(b)
    sp, su, se = _ssh_fields(b, old)
    esq, host, porta, base = _endpoint(b, old)
    db.x("UPDATE servers SET name=?,base_url=?,auth_type=?,credentials_enc=?,verify_tls=?,adapter=?,tags=?,enabled=?,"
         "auto_restart=?,version=NULL,ssh_port=?,ssh_user=?,ssh_pass_enc=?,scheme=?,host=?,port=? WHERE id=?",
         (b.name, base, b.auth_type, _creds(b, old), int(b.verify_tls), b.adapter, json.dumps(b.tags),
          int(b.enabled), int(b.auto_restart), sp, su, se, esq, host, porta, sid))
    return public(_server(sid))


@api.delete("/servers/{sid}", status_code=204)
def del_server(sid: int):
    s = _server(sid)
    db.x("DELETE FROM streams WHERE server_id=?", (sid,))
    db.x("DELETE FROM servers WHERE id=?", (sid,))
    db.add_event("info", "server_removed", "Servidor removido", s)
    return Response(status_code=204)


@api.post("/servers/{sid}/test")
async def test_server(sid: int):
    """Teste somente leitura: lista streams e detecta perfil/versão."""
    s = _server(sid)
    st = db.get_settings()
    creds = decrypt_obj(s["credentials_enc"]) if s["credentials_enc"] else {}
    try:
        a = await build_for_server(s, creds, st["request_timeout_s"])
        try:
            streams = await a.list_streams()
            return {"ok": True, "profile": a.profile, "streams": len(streams), "version": await a.detect_version()}
        finally:
            await a.close()
    except AdapterError as e:
        return {"ok": False, "error": str(e)}


# SSH ----------------------------------------------------------------------------
class SSHDefaultIn(BaseModel):
    port: Optional[int] = None
    user: Optional[str] = None
    password: Optional[str] = None      # vazio/omitido = manter
    clear: bool = False                 # True = apagar usuário, senha e porta padrão


def _ssh_default_public():
    d = sshm.get_default(db)
    return {"port": d["port"], "user": d["user"], "has_password": bool(d["password_enc"])}


@api.get("/ssh-padrao")
def ssh_default_get():
    return _ssh_default_public()


@api.put("/ssh-padrao")
def ssh_default_put(b: SSHDefaultIn):
    if b.port is not None and not 1 <= b.port <= 65535:
        raise HTTPException(422, "porta SSH inválida (1 a 65535)")
    sshm.set_default(db, b.port, b.user, b.password, b.clear)
    return _ssh_default_public()


async def _ssh_do(sid: int, kind: str, cmd: str, texto: str):
    s = _server(sid)
    try:
        host, port, user, pw = sshm.resolve(s, sshm.get_default(db))
    except sshm.SSHError as e:
        raise HTTPException(422, str(e))
    try:
        code = await sshm.run(host, port, user, pw, cmd) if cmd else await sshm.run(host, port, user, pw, "true")
    except sshm.SSHError as e:
        db.add_event("warning", "ssh_error", f"SSH falhou ({texto}): {e}", s, None, {"user": user, "port": port})
        return {"ok": False, "error": str(e)}
    if code not in (0, None):
        msg = f"o servidor respondeu com código {code}"
        db.add_event("warning", "ssh_error", f"SSH falhou ({texto}): {msg}", s, None, {"user": user, "port": port})
        return {"ok": False, "error": msg}
    if kind != "ssh_test":
        db.add_event("warning", kind, f"{texto} via SSH (usuário {user}, porta {port})", s, None, {"user": user, "port": port})
    return {"ok": True}


@api.post("/servers/{sid}/ssh/test")
async def ssh_test(sid: int):
    return await _ssh_do(sid, "ssh_test", "", "teste de conexão")


@api.post("/servers/{sid}/ssh/restart-service")
async def ssh_restart_service(sid: int):
    return await _ssh_do(sid, "ssh_restart_service", sshm.CMD_SERVICE, "Serviço Flussonic reiniciado")


@api.post("/servers/{sid}/ssh/reboot")
async def ssh_reboot(sid: int):
    return await _ssh_do(sid, "ssh_reboot", sshm.CMD_REBOOT, "Reinício do servidor solicitado")


# CDNs (somente leitura: sem reinício de stream nem SSH) ----------------------------
class CdnIn(BaseModel):
    name: str
    scheme: Optional[str] = None
    host: Optional[str] = None
    base_url: Optional[str] = None
    port: Optional[int] = None
    auth_type: str = "none"             # none = só disponibilidade; basic/bearer = lê também os streams
    username: Optional[str] = None
    password: Optional[str] = None      # omitido na edição = manter
    verify_tls: bool = True
    read_only: bool = True              # True = só leitura: sem botão de reiniciar canal
    preview_token: Optional[str] = None  # token das miniaturas (?token=), separado da senha; omitido/vazio = manter


def _cdn(cid):
    c = db.one("SELECT * FROM cdns WHERE id=?", (cid,))
    if not c:
        raise HTTPException(404, "CDN não encontrada")
    return c


def _cdn_public(c):
    return {k: v for k, v in c.items() if k not in ("credentials_enc", "preview_token_enc")} | {
        "has_password": bool(c["credentials_enc"]), "has_preview_token": bool(c["preview_token_enc"])}


def _cdn_save(b: CdnIn, old=None):
    if b.auth_type not in ("none", "basic", "bearer"):
        raise HTTPException(422, "auth_type inválido")
    esq, host, porta, base = _endpoint(b, old)
    tok = encrypt_obj({"token": b.preview_token}) if b.preview_token else (old or {}).get("preview_token_enc")
    return (b.name, base, esq, host, porta, b.auth_type, _creds(b, old), int(b.verify_tls), int(b.read_only), tok)


@api.get("/cdns")
def list_cdns():
    return [_cdn_public(c) for c in db.q("SELECT * FROM cdns ORDER BY name")]


@api.post("/cdns", status_code=201)
def add_cdn(b: CdnIn):
    cid = db.x("INSERT INTO cdns(name,base_url,scheme,host,port,auth_type,credentials_enc,verify_tls,read_only,preview_token_enc,created_at) VALUES(?,?,?,?,?,?,?,?,?,?,?)",
               (*_cdn_save(b), iso(utcnow())))
    return _cdn_public(_cdn(cid))


@api.put("/cdns/{cid}")
def edit_cdn(cid: int, b: CdnIn):
    old = _cdn(cid)
    db.x("UPDATE cdns SET name=?,base_url=?,scheme=?,host=?,port=?,auth_type=?,credentials_enc=?,verify_tls=?,read_only=?,preview_token_enc=?,status='unknown' WHERE id=?",
         (*_cdn_save(b, old), cid))
    return _cdn_public(_cdn(cid))


class CdnStreamRef(BaseModel):
    name: str


@api.get("/cdns/{cid}/streams")
async def cdn_streams(cid: int):
    """Leitura ao vivo dos streams da CDN (não grava nada)."""
    c = _cdn(cid)
    st = db.get_settings()
    try:
        a = await monitor.factory(c, st["request_timeout_s"])
    except AdapterError as e:
        raise HTTPException(502, str(e))
    try:
        out = [{"name": x.name, "title": x.title, "status": x.status, "bitrate": x.bitrate, "lag_s": x.lag_s, "uptime_s": x.uptime_s,
                "reasons": evaluate(x, st["delay_threshold_s"])} for x in await a.list_streams()]
    except AdapterError as e:
        raise HTTPException(502, str(e))
    finally:
        await a.close()
    return sorted(out, key=lambda r: (not r["reasons"], r["name"]))


@api.post("/cdns/{cid}/streams/restart")
async def cdn_restart(cid: int, b: CdnStreamRef):
    c = _cdn(cid)
    if c["read_only"]:
        raise HTTPException(403, "esta CDN está marcada como somente leitura")
    try:
        a = await monitor.factory(c, db.get_settings()["request_timeout_s"])
    except AdapterError as e:
        raise HTTPException(502, str(e))
    try:  # server_id vazio: eventos e evidências não se misturam com os hotéis
        ok = await monitor.restart_stream({"id": None, "name": f"CDN {c['name']}"}, b.name, a, ["solicitado pelo usuário"], auto=False)
    finally:
        await a.close()
    return {"ok": ok}


_PREVIEW_MOTIVO = {400: "Miniatura desativada neste canal (libere o protocolo mp4 na configuração do stream).",
                   401: "A CDN exige autenticação para a miniatura.", 403: "A CDN negou a miniatura (canal com restrição ou token).",
                   404: "Sem imagem: o canal está fora do ar ou ainda sem quadro."}


@api.get("/cdns/{cid}/preview/{name:path}")
async def cdn_preview(cid: int, name: str):
    """Miniatura ao vivo: `preview.mp4` da CDN [C manual Flussonic, "MP4 video thumbnails"], repassada pela central.
    Em falha devolve 502 com o motivo em português (a tela do painel mostra no quadro)."""
    c = _cdn(cid)
    try:
        async with httpx.AsyncClient(timeout=db.get_settings()["request_timeout_s"], verify=bool(c["verify_tls"])) as cl:
            tok = decrypt_obj(c["preview_token_enc"]).get("token") if c["preview_token_enc"] else None
            r = await cl.get(f"{c['base_url']}/{quote(name)}/preview.mp4", params={"token": tok} if tok else None)
    except httpx.HTTPError:
        return JSONResponse({"error": "A CDN não respondeu a tempo."}, status_code=502)
    if r.status_code == 200 and r.content:
        return Response(r.content, media_type="video/mp4", headers={"Cache-Control": "no-store"})
    return JSONResponse({"error": _PREVIEW_MOTIVO.get(r.status_code, f"A CDN respondeu HTTP {r.status_code}."), "http": r.status_code}, status_code=502)


@api.delete("/cdns/{cid}", status_code=204)
def del_cdn(cid: int):
    _cdn(cid)
    db.x("DELETE FROM cdns WHERE id=?", (cid,))
    return Response(status_code=204)


@api.get("/overview")
def overview(server_id: Optional[int] = None, state: Optional[str] = None, only_problems: bool = False):
    out, dflt = [], sshm.get_default(db)
    for s in db.q("SELECT * FROM servers ORDER BY name"):
        if server_id and s["id"] != server_id:
            continue
        rows = db.q("SELECT * FROM streams WHERE server_id=? AND present=1", (s["id"],))
        for r in rows:
            r["reasons"] = json.loads(r["reasons"])
            r.pop("raw", None)
            r["auto_restart_effective"] = bool(s["auto_restart"]) if r["auto_restart"] is None else bool(r["auto_restart"])
            r["problem_real"] = bool(r["problem"])             # o que a coleta viu
            r["problem"] = bool(r["problem"]) and not r["ignored"]  # o que conta como problema (ignorado não conta)
        rows.sort(key=lambda r: (not r["problem"], r["name"]))
        if state:
            rows = [r for r in rows if (r["status"] or "") == state]
        if only_problems:
            rows = [r for r in rows if r["problem"]]
        out.append({**public(s, dflt), "streams": rows})
    return out


class StreamRef(BaseModel):
    server_id: int
    name: str


class StreamSetting(StreamRef):
    auto_restart: Optional[bool] = None  # None = herdar do servidor


class StreamIgnore(StreamRef):
    ignored: bool
    note: Optional[str] = None


@api.put("/streams/ignore")
def stream_ignore(b: StreamIgnore):
    s = _server(b.server_id)
    if not db.one("SELECT 1 x FROM streams WHERE server_id=? AND name=?", (b.server_id, b.name)):
        raise HTTPException(404, "stream não encontrado")
    note = (b.note or "").strip()[:200] or None
    db.x("UPDATE streams SET ignored=?, ignore_note=?, ignored_at=? WHERE server_id=? AND name=?",
         (int(b.ignored), note if b.ignored else None, iso(utcnow()) if b.ignored else None, b.server_id, b.name))
    db.add_event("info", "stream_ignored" if b.ignored else "stream_unignored",
                 ("Stream ignorado" + (f": {note}" if note else "")) if b.ignored else "Stream voltou a ser monitorado",
                 s, b.name)
    return {"ok": True}


@api.post("/streams/restart")
async def manual_restart(b: StreamRef):
    s = _server(b.server_id)
    st = db.get_settings()
    try:
        a = await monitor.factory(s, st["request_timeout_s"])
    except AdapterError as e:
        raise HTTPException(502, str(e))
    try:
        ok = await monitor.restart_stream(s, b.name, a, ["solicitado pelo usuário"], auto=False)
    finally:
        await a.close()
    return {"ok": ok}


@api.put("/streams/settings")
def stream_setting(b: StreamSetting):
    _server(b.server_id)
    v = None if b.auto_restart is None else int(b.auto_restart)
    db.x("INSERT INTO streams(server_id,name,auto_restart) VALUES(?,?,?) ON CONFLICT(server_id,name) DO UPDATE SET auto_restart=excluded.auto_restart",
         (b.server_id, b.name, v))
    return {"ok": True}


@api.get("/stats")
def get_stats(periodo: str = Query("24h")):
    if periodo not in stats.PERIODOS:
        raise HTTPException(422, "periodo deve ser " + ", ".join(stats.PERIODOS))
    return stats.cached(db, periodo, utcnow())


@api.get("/events")
def events(server_id: Optional[int] = None, stream: Optional[str] = None, level: Optional[str] = None,
           kind: Optional[str] = None, since: Optional[str] = None, until: Optional[str] = None,
           limit: int = Query(200, le=1000), offset: int = 0):
    w, a = [], []
    for col, val, op in (("server_id", server_id, "="), ("stream", stream, "="), ("level", level, "="),
                         ("kind", kind, "="), ("ts", since, ">="), ("ts", until, "<=")):
        if val is not None:
            w.append(f"{col}{op}?"); a.append(val)
    sql = "SELECT * FROM events" + (" WHERE " + " AND ".join(w) if w else "") + " ORDER BY id DESC LIMIT ? OFFSET ?"
    return db.q(sql, (*a, limit, offset))


@api.get("/snapshots")
def snapshots(server_id: Optional[int] = None, stream: Optional[str] = None, limit: int = Query(100, le=500)):
    w, a = [], []
    if server_id: w.append("server_id=?"); a.append(server_id)
    if stream: w.append("stream=?"); a.append(stream)
    return db.q("SELECT id,ts,server_id,server_name,stream,stream_title,reason FROM snapshots" +
                (" WHERE " + " AND ".join(w) if w else "") + " ORDER BY id DESC LIMIT ?", (*a, limit))


@api.get("/snapshots/{snap_id}")
def snapshot(snap_id: int, download: bool = False):
    r = db.one("SELECT * FROM snapshots WHERE id=?", (snap_id,))
    if not r:
        raise HTTPException(404)
    r["raw"] = json.loads(r["raw"])
    headers = {"Content-Disposition": f'attachment; filename="snapshot-{snap_id}.json"'} if download else None
    return JSONResponse(r, headers=headers)


@api.get("/settings")
def get_settings():
    return db.get_settings()


@api.put("/settings")
def put_settings(values: dict):
    try:
        db.set_settings(values)
    except ValueError as e:
        raise HTTPException(422, str(e))
    return db.get_settings()


class ChannelIn(BaseModel):
    type: str
    name: str
    config: dict = {}
    min_level: str = "warning"
    enabled: bool = True


@api.get("/channels")
def channels():
    return [{k: v for k, v in c.items() if k != "config_enc"} for c in db.q("SELECT * FROM channels")]


@api.post("/channels", status_code=201)
def add_channel(c: ChannelIn):
    if c.type not in CHANNEL_TYPES:
        raise HTTPException(422, f"tipo inválido; use {list(CHANNEL_TYPES)}")
    cid = db.x("INSERT INTO channels(type,name,config_enc,min_level,enabled) VALUES(?,?,?,?,?)",
               (c.type, c.name, encrypt_obj(c.config), c.min_level, int(c.enabled)))
    return {"id": cid}


class ChannelEdit(BaseModel):
    name: Optional[str] = None
    min_level: Optional[str] = None
    enabled: Optional[bool] = None
    config: Optional[dict] = None   # mesclada com a atual: só os campos informados mudam (segredos não voltam do servidor)


@api.put("/channels/{cid}")
def edit_channel(cid: int, c: ChannelEdit):
    old = db.one("SELECT * FROM channels WHERE id=?", (cid,))
    if not old:
        raise HTTPException(404, "canal não encontrado")
    if c.min_level is not None and c.min_level not in ("info", "warning", "critical"):
        raise HTTPException(422, "min_level inválido")
    cfg = decrypt_obj(old["config_enc"]) if old["config_enc"] else {}
    if c.config:
        cfg = {**cfg, **c.config}
    db.x("UPDATE channels SET name=?,min_level=?,enabled=?,config_enc=? WHERE id=?",
         (c.name or old["name"], c.min_level or old["min_level"],
          int(c.enabled) if c.enabled is not None else old["enabled"], encrypt_obj(cfg), cid))
    return {k: v for k, v in db.one("SELECT * FROM channels WHERE id=?", (cid,)).items() if k != "config_enc"}


@api.delete("/channels/{cid}", status_code=204)
def del_channel(cid: int):
    db.x("DELETE FROM channels WHERE id=?", (cid,))
    return Response(status_code=204)


@api.post("/channels/{cid}/test")
async def test_channel(cid: int):
    ch = db.one("SELECT * FROM channels WHERE id=?", (cid,))
    if not ch:
        raise HTTPException(404)
    err = await notifier.send_one(ch, {"level": "info", "kind": "test", "message": "Teste de notificação",
                                       "server_name": None, "stream": None, "ts": iso(utcnow())})
    return {"ok": err is None, "error": err}


app.mount("/api", api)


@app.get("/health")
def health():
    return {"ok": True, "versao": VERSAO}


def _pagina(nome):
    html = open(f"static/{nome}", encoding="utf-8").read().replace("{{VERSAO}}", VERSAO)
    return Response(html, media_type="text/html; charset=utf-8")


@app.get("/")
def index(_=Depends(require_auth)):
    return _pagina("index.html")


@app.get("/tv")
def tv(_=Depends(require_auth)):
    return _pagina("tv.html")


@app.get("/canais")
def canais(_=Depends(require_auth)):
    return _pagina("canais.html")


@app.get("/graficos")
def graficos(_=Depends(require_auth)):
    return _pagina("graficos.html")
