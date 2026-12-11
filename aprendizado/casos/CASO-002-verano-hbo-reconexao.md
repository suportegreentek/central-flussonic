# CASO-002 — Verano Stay: HBO conecta e desconecta o tempo todo

| Item | Valor |
|---|---|
| Data | 2026-12-10 |
| Hotel | Verano Stay (host `veranostay`) |
| Versão | Flussonic 23.01 |
| Canal | `stream 40` (HBO), fornecedor GT |
| Acesso | SSH porta 2227, painel porta 7777 |
| Resultado | Entrada `m4s://` instável. Troca para `tshttp://` estabilizou. |
| Estado ao fim | `stream 40` com entradas `tshttp://`. |

## 1. Sintoma

1. O HBO conecta e desconecta da origem sem parar.
2. No painel do fornecedor (só leitura), aba Play Sessions: os nossos clientes entram e saem a cada ~30 s.
3. O painel web do nosso Flussonic **não** quebra (diferente do CASO-001).

## 2. O que já tinha sido testado antes

| Teste | Resultado |
|---|---|
| Trocar o token | Não resolveu. |
| Limite do token | Longe do limite. |
| Outros canais, mesmo servidor e mesmo token | Normais. Só o HBO cai. |
| Outros hotéis com a mesma versão | Mesmo problema no HBO. |
| VLC lendo o HBO em MPEG-TS | Estável. |
| Fonte do fornecedor (painel dele) | Não cai. Só as nossas sessões caem. |

## 3. Passos do diagnóstico

| Passo | Ação | Resultado | O que aprendemos |
|---|---|---|---|
| 1 | `curl .../streamer/api/v3/streams/40` | `200`. Trilhas `a1`, `a2` (aac), `v1` (h264) e `l1` **`scte27`**. Entradas com `bytes: 0` e `opened_at` de segundos atrás. | Mesma trilha do CASO-001. O 23.01 mostra a trilha sem quebrar. `opened_at` sempre recente = reconectando. |
| 2 | `dpkg -l \| grep flussonic` | `23.01` | — |
| 3 | `grep '\[40\]' flussonic.log \| tail -n 40` | `source closed ... reason => tcp_closed` e `timeout`, a cada poucos segundos | As duas entradas caem em ciclo. |
| 4 | Contar quedas por entrada | `b.gt.tv.br`: 231. `a.gt.tv.br`: 449. | Não é uma entrada ruim. São as duas. |
| 5 | Hipótese do fornecedor: "biblioteca/ffmpeg antigo no Linux". Teste com o `ffmpeg` 4.2.5 (o antigo, que vem no Flussonic), lendo `http://b.gt.tv.br:8080/HBO/mpegts?token=<TOKEN>` por 40 s e depois 300 s | Zero erro, zero queda, zero reconexão | A origem é estável. O próprio `ffmpeg` antigo recebe sem problema. Hipótese do fornecedor descartada. |
| 6 | Dono trocou as entradas para `tshttp://b.gt.tv.br:8080/HBO/mpegts?token=<TOKEN>` (e a mesma para `a.`) + `reload` | Última queda `m4s` às 20:23:50 UTC (`reconfigured`). Com `tshttp`, nenhuma queda. 26 MB recebidos na primeira conferência. | **Resolvido** trocando o protocolo de entrada. |

Comandos usados: `02-COMANDOS.md` seções 4.3, 5 e `03-LOGS.md` seção 3.

## 4. Conclusão

- **[C]** Com `m4s://` o HBO cai a cada poucos segundos. Com `tshttp://`, mesma origem e mesmo token, fica estável.
- **[C]** A origem é estável: `ffmpeg` (5 min) e VLC recebem sem queda. O painel do fornecedor mostra a fonte dele estável.
- **[C]** Não é biblioteca do Linux nem `ffmpeg`: o `ffmpeg` antigo do servidor recebeu sem erro.
- **[M]** `m4s` é protocolo próprio do Flussonic, só entre servidores Flussonic (p. 61 e p. 242). Por isso só clientes Flussonic sofrem; o VLC usa outro caminho.
- **[H]** Causa provável: o cliente `m4s` do Flussonic lida mal com a trilha `scte27`. Indício: só o HBO tem essa trilha e só o HBO cai. Não provado.

## 5. Estado ao fim e pendências

1. `stream 40` (HBO) usa `tshttp://`. Observado estável por pouco tempo. Confira de novo após algumas horas:
   ```bash
   grep '\[40\]' /var/log/flussonic/flussonic.log | grep -c 'closed'
   ```
   O número não deve crescer.
2. `stream 41` (HBO2) ainda usa `m4s://`. Verifique se tem o mesmo problema.
3. Outros hotéis com HBO em `m4s://`: aplique a mesma troca, com backup antes (`02-COMANDOS.md`, seção 3).

## 6. Lições

1. Para separar "origem" de "receptor", leia a mesma origem com outra ferramenta (`ffmpeg`, VLC). Se a outra ferramenta fica estável, o defeito está no receptor.
2. Contra uma hipótese teimosa, rode o teste barato e mostre o resultado. Aqui: 5 min de `ffmpeg` sem erro.
3. Sintoma parecido em versões diferentes pode ter efeito diferente: no 21.10 quebra o painel (CASO-001); no 23.01 derruba a entrada.
4. Trocar o protocolo de entrada é uma correção simples e reversível. Teste antes de pensar em atualização ou troca de servidor.
