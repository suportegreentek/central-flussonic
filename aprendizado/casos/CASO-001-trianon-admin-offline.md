# CASO-001 — Trianon Paulista: painel web em "Offline mode"

| Item | Valor |
|---|---|
| Data | 2026-12-10 |
| Hotel | Trianon Paulista |
| Versão | Flussonic 21.10 |
| Acesso | SSH porta 2227, painel porta 7777 (local: 80) |
| Resultado | Causa achada: canal HBO (stream `13`) traz trilha `scte27`. O 21.10 quebra ao mostrá-la. |
| Estado ao fim | **HBO desligado** (`disabled true`) no Trianon. Aguardando decisão. |

## 1. Sintoma

1. O painel `/admin/` mostra "Offline mode".
2. Contadores de canais em 0. Telas de Mídia e Configuração não carregam.
3. No navegador: o WebSocket `/flussonic/api/events` abre e fecha em 0,1 s com código `1011` (erro interno).
4. Páginas HTML, `/flussonic/api/server` e `/admin3/api/ui_settings` respondem `200`.

Conclusão do sintoma: rede e porta estão boas. O defeito está dentro do servidor, na hora de montar os dados do painel.

## 2. Passos do diagnóstico

| Passo | Ação | Resultado | O que aprendemos |
|---|---|---|---|
| 1 | `dpkg -l \| grep flussonic` | `21.10` | Versão antiga. |
| 2 | `grep -iE 'error\|crash' /var/log/flussonic/flussonic.log \| tail` | `function_clause` em `web_admin_ws:websocket_handle/3`, via `c2_16_21:to_old`, com `detail => scte27`, `reason => unmatched_type` | O painel pede `read_config`. O servidor converte os dados para o formato do painel antigo. Não existe conversão para trilha `scte27`. O processo morre e o WebSocket fecha com `1011`. |
| 3 | `curl .../streamer/api/v3/streams` | `500` (`case_clause`, mesmo `scte27`) | A API v3 de lista também quebra pelo mesmo dado. |
| 4 | O dono reiniciou o serviço inteiro | Erro voltou em segundos | O dado não fica guardado na memória antiga. Ele vem do sinal ao vivo. |
| 5 | `stream_restart/12` (CineMax, suspeito pelo índice do erro) | `true`, erro continua | Reiniciar canal não resolve. |
| 6 | `grep -rl scte27 /var/lib/flussonic /etc/flussonic` | Nada | Não é cache em disco. Confirma: vem do sinal. |
| 7 | Dono olhou o CineMax na origem do fornecedor | Sem trilha de legenda | O CineMax provavelmente não é o culpado. |
| 8 | Backup + comentar o bloco `stream 12` inteiro + `reload` | Erro continua, agora em outro canal | O índice no caminho do erro (`streams,11`) **não** identifica o canal com segurança. Bloco restaurado. |
| 9 | Dono informou: "o HBO tem essa trilha de legenda". `curl .../streamer/api/v3/streams/13` | `Server error` | Primeira evidência direta: o HBO falha sozinho na API. |
| 10 | Backup + comentar só a entrada `a.gt.tv.br` do HBO + `reload` | Erro passa para `inputs,0` (`b.gt.tv.br`) | As duas entradas do fornecedor trazem a trilha. Tirar uma não basta. Entrada restaurada. |
| 11 | `disabled true` no `stream 13` + `reload` | `/streamer/api/v3/streams` = `200`. Log sem `scte27`. | **Confirmado.** Sem o HBO, o painel e a API funcionam. |

## 3. Conclusão

- **[C]** No Flussonic 21.10, a trilha `scte27` do HBO (fornecedor GT) quebra o painel web e a lista da API v3.
- **[C]** No Flussonic 23.01 (Verano Stay, CASO-002), a API mostra a mesma trilha `scte27` sem quebrar.
- **[H]** Atualizar o Trianon para 23.x deve resolver. Não testado aqui. O manual recomenda atualizar ao menos a cada três meses. **[M]** p. 12
- **[C]** O erro **não** está no Linux, nas bibliotecas nem no `ffmpeg`. A falha é no código do próprio Flussonic (`c2_16_21.erl`, `web_admin_ws.erl`), que não usa `ffmpeg`.

## 4. Estado ao fim e pendências

1. HBO (`stream 13`) está **desligado** no Trianon. Os hóspedes estão sem HBO.
2. Backups no servidor:
   - `/root/flussonic.conf.bak.1796929206` — antes de qualquer mudança.
   - `/root/flussonic.conf.bak2.*` — antes das mudanças no HBO.
3. Opções:
   - a. Atualizar o Flussonic para 23.x e religar o HBO. **[H]** resolve.
   - b. Religar o HBO com entradas `tshttp://` (como no CASO-002). **[H]** não testado. A trilha `scte27` pode vir também pelo MPEG-TS.
   - c. Deixar o HBO desligado até decidir.
4. Para religar: troque `disabled true;` por `disabled false;` no `stream 13` e rode `service flussonic reload`.

## 5. Observação sobre `/flussonic/api/media`

Esse endereço devolveu `404` o tempo todo, inclusive com o painel já funcionando. **[C]**
Não use o `404` nele como sinal deste defeito.

## 6. Lições

1. Reiniciar não resolve quando o dado ruim vem do sinal ao vivo. Ele volta em segundos.
2. Para achar o canal culpado, teste a API **canal por canal** (`02-COMANDOS.md`, seção 4.4). É mais rápido que desligar canais.
3. O número no caminho do erro é posição em lista, não nome de canal.
4. Pergunte a quem conhece os canais. A informação "o HBO tem legenda" encurtou o diagnóstico.
5. Faça backup antes de cada edição. Restaure o que não ajudou.

## 7. Segurança (pendente)

1. O painel fica aberto na internet em HTTP sem criptografia.
2. O painel envia usuário e senha na URL do WebSocket (`fluadmin=` em Base64). Qualquer um no caminho lê.
3. A senha de `root` e a do painel circularam em conversas. Troque as duas em todos os hotéis que as usam.
4. Recomendado: acesso por VPN ou firewall, e login SSH por chave.
