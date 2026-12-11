"""Perfis de API por geração do Flussonic.

Fonte: manual oficial FMS (fms_en.pdf, © 2025, seção 2.3.3 API) — descreve a versão ATUAL,
não 21.10/23.01. Ver docs/DISCOVERY.md para o que está confirmado e o que falta.
[C] = confirmado no manual   [H] = hipótese, confirmar com tools/discover.py (lê /streamer/api/v3/schema)
"""
# [Campo] Testado em servidor real, fora do manual (Trianon 21.10 e Verano 23.01): /flussonic/api/media dá 404 nos dois; o v3 responde nos dois.
# O perfil "legacy" continua escolhível à mão, mas o modo automático não cai mais nele.
AUTO_ORDER = ["v3"]

PROFILES = {
    "v3": {
        "list_path": "/streamer/api/v3/streams",          # [C]
        "list_key": "streams",                            # [C] {"streams":[...],"next","prev","estimated_count"}
        "list_params": {"limit": 100},                    # [C] limit=
        "cursor_param": "cursor",                         # [C] valor de "next" vai em cursor=
        "next_key": "next",                               # [C]
        "get_path": "/streamer/api/v3/streams/{name}",    # [C] "/" do nome codificado como %2F
        # Tentados em ordem; só passa ao próximo se o servidor responder 404/405 (endereço inexistente).
        # O que funcionou fica lembrado por servidor. Outras versões podem usar outro endereço.
        "restart_candidates": [
            ("GET", "/flussonic/api/stream_restart/{name}"),            # [C] confirmado no Streamer 21.10 e no 23.01 (200 "true")
            ("POST", "/streamer/api/v3/streams/{name}/restart"),        # [H] NÃO existe no 23.01 (404 em servidor real); só para versões ainda não vistas
            ("POST", "/flussonic/api/v3/streams/{name}/restart"),       # [H]
        ],
        "version_paths": ["/streamer/api/v3/config", "/streamer/api/v3/config/stats"],  # [C] existem; campo de versão [H]
        "status_keys": ["status", "state"],               # [H] o manual não mostra stats.status
        "bitrate_keys": ["bitrate", "input_bitrate"],     # [C] stats.bitrate (usado em filtro); unidade [H] kbit/s
        # [C] stats.ts_delay (sort) e stats.delay (filtro "delay < 5000"); unidade [H] ms
        "lag_keys": [("ts_delay", 1000.0), ("delay", 1000.0), ("lag_ms", 1000.0)],
        "opened_at_keys": ["opened_at", "start_running_at"],  # [C] epoch em ms
    },
    # [Campo] 21.10: a v3 de streams existe e funciona (lista 200). Este perfil antigo não respondeu em nenhum servidor
    # testado (404). Fica só por compatibilidade; o resto é hipótese.
    "legacy": {
        "list_path": "/flussonic/api/media",
        "list_key": "streams",
        "list_params": {},
        "cursor_param": None,
        "get_path": "/flussonic/api/media_info/{name}",
        "restart_candidates": [("GET", "/flussonic/api/stream_restart/{name}")],
        "version_paths": ["/flussonic/api/server", "/flussonic/api/config"],
        "status_keys": ["status", "state"],
        "bitrate_keys": ["input_bitrate", "bitrate"],
        "lag_keys": [("lag_ms", 1000.0), ("lag", 1.0), ("ts_delay", 1.0)],
        "opened_at_keys": ["opened_at", "started_at", "start_running_at"],
    },
}
