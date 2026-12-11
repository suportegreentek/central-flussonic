# 01 — Conceitos

Vocabulário mínimo para ler a configuração, a API e os logs do Flussonic.

## 1. Arquivo de configuração

- O arquivo é `/etc/flussonic/flussonic.conf`. **[M]** (várias páginas, ex.: p. 128)
- Cada canal é um bloco `stream <nome> { ... }`.
- Depois de editar o arquivo, aplique com `service flussonic reload`. **[M]** p. 128

Exemplo real (tokens removidos):

```
stream 40 {
  input tshttp://b.gt.tv.br:8080/HBO/mpegts?token=<TOKEN> user_agent=GREENTEK@VERANO-STAY;
  input tshttp://a.gt.tv.br:8080/HBO/mpegts?token=<TOKEN> user_agent=GREENTEK@VERANO-STAY;
  title HBO;
  protocols dash hls player tshttp;
  push udp://br0@224.2.2.40:1001;
}
```

## 2. Partes de um stream

| Linha | O que faz |
|---|---|
| `stream 40 {` | Nome do canal. Aqui o nome é o texto `40`. Não é número de posição. |
| `title HBO;` | Nome que aparece para as pessoas. |
| `input ...;` | Origem do sinal. Pode haver várias. A primeira é a principal; as outras são reserva (failover). **[M]** p. 105 (exemplo `failover_example_stream1`) |
| `push udp://...;` | Para onde o Flussonic envia o sinal. Nos hotéis: multicast UDP para o modulador. |
| `protocols ...;` | Formatos que o Flussonic **oferece** para quem assiste (HLS, DASH...). Não é a entrada. |
| `source_timeout=N` | Segundos sem receber quadros até considerar a origem perdida. Padrão 60 s. **[M]** p. 105 |
| `disabled true;` | Desliga o canal sem apagar o bloco. **[C]** (usado no CASO-001) |

## 3. Nome, posição e título

Três coisas diferentes. Confundir as três atrapalha o diagnóstico.

| Campo | Exemplo | Onde aparece |
|---|---|---|
| Nome (`name`) | `"12"` | Configuração e URL da API: `/streamer/api/v3/streams/12` |
| Posição (`position`) | `11` | Lista da API v3. Começa em 0. **[C]** |
| Título (`title`) | `CINEMAX` | Painel web |

Atenção: um caminho de erro como `streams,11,...` no log usa um **índice da lista**, não o nome.
No CASO-001 esse índice não apontou o canal certo de forma confiável. Use o teste por canal (02-COMANDOS, seção 4.4).

## 4. Protocolos de entrada usados nos hotéis

| Protocolo | O que é |
|---|---|
| `m4s://` | Protocolo próprio do Flussonic, só entre servidores Flussonic. **[M]** p. 61 e p. 242. O `ffmpeg` e o VLC não abrem `m4s://`. |
| `tshttp://` | MPEG-TS sobre HTTP. Padrão comum. **[M]** p. 91 (lista de tipos de ingestão). No fornecedor GT, a URL termina em `/mpegts?token=<TOKEN>`. **[C]** |
| `udp://` | Multicast. Usado na **saída** (`push`) para o modulador. |

## 5. Trilhas (tracks)

Cada sinal tem trilhas. A API mostra as trilhas em `inputs[].stats.media_info.tracks`. **[C]**

| `track_id` | Tipo | Exemplo de `codec` |
|---|---|---|
| `v1` | Vídeo | `h264` |
| `a1`, `a2` | Áudio (um por idioma) | `aac` |
| `l1` | Dados / legenda | `scte27` |

`scte27` é uma trilha de legenda (padrão SCTE-27). O canal HBO do fornecedor GT traz essa trilha. Os outros canais não. **[C]**

## 6. Painel web e API

- O painel web (`/admin/`) recebe os dados por um WebSocket em `/flussonic/api/events`. **[C]**
- Se esse WebSocket fecha com código `1011`, o painel mostra "Offline mode". **[C]** (CASO-001)
- API nova (v3): `/streamer/api/v3/streams` (lista) e `/streamer/api/v3/streams/<nome>` (um canal). **[C]**
- Resumo do servidor: `/flussonic/api/server`. **[C]**
- Reiniciar um canal: `/flussonic/api/stream_restart/<nome>`. **[C]** confirmado no 21.10 (ver `DOCUMENTACAO.md`).

## 7. Reload x restart

| Ação | Efeito |
|---|---|
| `service flussonic reload` | Lê a configuração de novo. Canais alterados reiniciam; os outros continuam. **[M]** p. 128 (comando) / **[C]** (efeito: log mostra `reason: reconfigured` só no canal alterado) |
| Reiniciar só um canal (API `stream_restart`) | Derruba e sobe só aquele canal. **[C]** |
| `systemctl restart flussonic` | Derruba **todos** os canais do hotel por alguns segundos. Usar só se necessário. |

## 8. Versões vistas em campo

| Hotel | Versão | Como ver |
|---|---|---|
| Trianon Paulista | 21.10 | `dpkg -l \| grep flussonic` |
| Verano Stay | 23.01 | idem |
| Origem do fornecedor (a.gt.tv.br) | 23.01 | Painel dele |

O manual recomenda atualizar todo mês, ou ao menos a cada três meses. **[M]** p. 12 (seção "Updating Flussonic")
