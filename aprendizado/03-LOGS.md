# 03 — Logs: onde ficam e o que procurar

## 1. Locais padrão

| Arquivo / comando | Conteúdo |
|---|---|
| `/var/log/flussonic/flussonic.log` | Log principal. Fonte nº 1 de diagnóstico. **[M]** p. 27 |
| `/var/log/flussonic/flussonic.log.1.gz` ... `.40.gz` | Logs antigos. Gira a cada 40 MB. Guarda até 40 arquivos. **[M]** p. 27 |
| `/var/log/flussonic/crash.log`, `access.log` | Logs específicos, mesma rotação. **[M]** p. 27 |
| `/var/log/syslog`, `/var/log/kern.log` | Problemas do sistema que afetam o Flussonic. **[M]** p. 27 |
| `journalctl -u flussonic` | Subida, parada e `reload` do serviço. **[C]** |

## 2. Fuso horário

O log do Flussonic é sempre em **UTC**. Não dá para mudar. **[M]** p. 27
Brasília = UTC − 3 h. Exemplo: `19:00` no log = `16:00` em Brasília.

## 3. Comandos de leitura

| Objetivo | Comando |
|---|---|
| Últimas linhas | `tail -n 50 /var/log/flussonic/flussonic.log` |
| Acompanhar ao vivo | `tail -f /var/log/flussonic/flussonic.log` (sair: Ctrl+C) |
| Só um canal | `grep '\[40\]' /var/log/flussonic/flussonic.log \| tail -n 40` |
| Só erros | `grep -iE 'error\|crash' /var/log/flussonic/flussonic.log \| tail -n 80` |
| Quedas de entrada | `grep 'source closed' /var/log/flussonic/flussonic.log \| tail` |
| Contar quedas de um canal | `grep '\[40\]' /var/log/flussonic/flussonic.log \| grep -c 'closed'` |
| Logs antigos | `zgrep 'source closed' /var/log/flussonic/flussonic.log.1.gz` |

Antes de mexer, guarde uma cópia: `cp /var/log/flussonic/flussonic.log /root/flussonic-antes.log`.

## 4. Como ler uma linha

```
2026-12-10 19:58:18.961 <0.7878.91> [40] lsi_sources:1035 source closed m4s://a.gt.tv.br:8080/HBO?token=<TOKEN> reason: #{reason => tcp_closed}
```

| Parte | Significado |
|---|---|
| `2026-12-10 19:58:18.961` | Data e hora em UTC. |
| `<0.7878.91>` | Processo interno do Erlang. Ignore. |
| `[40]` | Nome do canal. Use para filtrar. |
| `lsi_sources:1035` | Módulo e linha do código. `lsi_sources` = entradas (inputs). |
| `source closed ... reason: ...` | A entrada fechou, e o motivo. |

## 5. Mensagens importantes

| Mensagem | Significado | Caso |
|---|---|---|
| `source closed ... reason => tcp_closed` | A conexão da entrada caiu. Repetida a cada poucos segundos = entrada instável. | CASO-002 |
| `source closed ... reason => timeout` | A entrada ficou sem dados até o `source_timeout`. | CASO-002 |
| `source closed ... reason: reconfigured` | Fechou por causa de `reload`. Normal. | — |
| `source closed ... reason: shutdown` | Fechou porque o canal foi parado ou trocado. Normal. | — |
| `open source` / `source started` | A entrada abriu / começou a receber. | — |
| `((error)) ... function_clause ... web_admin_ws` | O painel web quebrou ao montar os dados. | CASO-001 |
| `unmatched_type`, `detail => scte27` | O Flussonic não sabe converter uma trilha `scte27`. | CASO-001 |
| `api_v3_openapi ... case_clause` | A API v3 quebrou ao montar a lista de canais (HTTP 500). | CASO-001 |

## 6. Ruído comum (normalmente não é a causa)

Estas linhas aparecem muito em canais saudáveis. **[C]** Não perca tempo com elas, a não ser que o defeito seja na saída UDP.

- `mpegts_encoder3 ... Stalled pid 211, 16 ms late. Unqueuing`
- `mpegts_encoder3 ... Trimming 52118 bytes on pid 211 ... to fit into CBR`
- `mpegts_encoder3 ... emitted fake packet to break CC`
- `udp_pusher2 ... Tuning muxer bitrate`
- `multiplexer_pid_on` / `multiplexer_pid_off ... prebuffer_empty` (aparece logo após reconexão)

## 7. Ao compartilhar logs

1. Apague `token=...` das URLs.
2. Apague `fluadmin=...` e cabeçalhos `authorization` (são usuário e senha).
3. Mande só as linhas do período do problema.
