# 02 — Comandos úteis

Cada comando: o que faz, quando usar, o que esperar.
Troque `<HOST>`, `<PORTA-SSH>`, `<USUARIO>`, `<SENHA>`, `<TOKEN>` pelos valores reais. Não grave os valores reais aqui.

## 1. Entrar no servidor

```bash
ssh -p <PORTA-SSH> root@<HOST>
```

Nos hotéis vistos, o SSH fica numa porta alta (ex.: 2227) e o painel na porta 7777. **[C]**

## 2. Ver o estado do servidor

| Comando | Mostra |
|---|---|
| `dpkg -l \| grep flussonic` | Versão instalada (ex.: `21.10`, `23.01`). |
| `systemctl is-active flussonic` | `active` se o serviço está no ar. |
| `systemctl show flussonic -p ActiveEnterTimestamp` | Quando o serviço subiu pela última vez. Útil para saber se alguém reiniciou. |
| `journalctl -u flussonic -n 20 --no-pager` | Últimos eventos do serviço: subida, parada, `Reloaded configuration`. |
| `df -h; free -h` | Disco e memória. Descarta falta de espaço/memória. |
| `ps aux --sort=-%cpu \| head` | Processos que mais usam CPU. O Flussonic aparece como `streamer`. **[C]** |

## 3. Editar a configuração com segurança

Siga a ordem. Não pule o passo 1.

1. Faça cópia de segurança:
   ```bash
   cp /etc/flussonic/flussonic.conf /root/flussonic.conf.bak.$(date +%s)
   ```
2. Ache a linha do canal:
   ```bash
   grep -n '^stream 40' /etc/flussonic/flussonic.conf
   ```
3. Veja o bloco inteiro (troque 292 pelo número achado):
   ```bash
   sed -n '292,300p' /etc/flussonic/flussonic.conf
   ```
4. Edite. Exemplos:
   - Comentar uma linha (ex.: linha 128): `sed -i '128 s/^/#/' /etc/flussonic/flussonic.conf`
   - Descomentar: `sed -i '128 s/^#//' /etc/flussonic/flussonic.conf`
   - Desligar um canal: troque `disabled false;` por `disabled true;` no bloco.
5. Confira o resultado com o comando do passo 3.
6. Aplique:
   ```bash
   service flussonic reload
   ```
   **[M]** p. 128. No servidor, isso chama `/opt/flussonic/contrib/control.erl reload` (ver `systemctl cat flussonic`). **[C]**
7. Confirme que aplicou:
   ```bash
   journalctl -u flussonic -n 5 --no-pager
   ```
   Espere ver `Reloaded configuration`.

Para desfazer: copie o backup de volta e repita os passos 6 e 7.

```bash
cp /root/flussonic.conf.bak.<NUMERO> /etc/flussonic/flussonic.conf
service flussonic reload
```

## 4. Consultar a API

Dentro do próprio servidor, use `127.0.0.1` e a porta local do painel.
No Trianon a porta local é 80 e a externa é 7777 (redirecionamento). **[C]** Se `curl` devolver `000`, a porta está errada.

### 4.1 O servidor responde?

```bash
curl -s -o /dev/null -w '%{http_code}\n' -u <USUARIO>:'<SENHA>' http://127.0.0.1:80/flussonic/api/server
```

`200` = API viva.

### 4.2 Lista de canais

```bash
curl -s -o /dev/null -w '%{http_code}\n' -u <USUARIO>:'<SENHA>' http://127.0.0.1:80/streamer/api/v3/streams
```

`200` = normal. `500` = algum canal tem dado que o Flussonic não consegue montar (ver CASO-001).

### 4.3 Um canal só

```bash
curl -s -u <USUARIO>:'<SENHA>' http://127.0.0.1:80/streamer/api/v3/streams/40 | python3 -m json.tool | less
```

Procure:
- `config_on_disk.inputs` — entradas configuradas.
- `inputs[].stats.bytes` e `opened_at` — se a entrada está recebendo e quando abriu. `opened_at` sempre recente = entrada reconectando.
- `inputs[].stats.media_info.tracks` — trilhas (vídeo, áudio, `scte27`...).
- `dvr_enabled` — se há gravação. `false` = nada gravado para perder.

### 4.4 Achar qual canal quebra a lista

Se 4.2 devolve `500`, teste um canal por vez. O canal com problema devolve erro; os outros devolvem `200`.

```bash
for s in $(grep -oP '^stream \K\S+' /etc/flussonic/flussonic.conf); do
  printf '%s ' "$s"
  curl -s -o /dev/null -w '%{http_code}\n' -u <USUARIO>:'<SENHA>' http://127.0.0.1:80/streamer/api/v3/streams/$s
done
```

**[C]** No CASO-001, `/streams/13` (HBO) devolveu `Server error` e `/streams/12` devolveu `200`.
Este laço é mais rápido e mais seguro que desligar canais um por um.

### 4.5 Reiniciar um só canal

```bash
curl -s -u <USUARIO>:'<SENHA>' http://127.0.0.1:80/flussonic/api/stream_restart/40
```

Resposta `true` = reiniciado. Derruba só esse canal por alguns segundos. **[C]**

## 5. Testar a origem sem o Flussonic (ffmpeg)

Serve para separar "problema na origem" de "problema no Flussonic".
O `ffmpeg` não abre `m4s://`. Use a URL MPEG-TS do mesmo canal.

```bash
timeout 305 /opt/flussonic/bin/ffmpeg -loglevel info \
  -i 'http://b.gt.tv.br:8080/HBO/mpegts?token=<TOKEN>' \
  -t 300 -f null - 2>&1 | grep -iE 'error|closed|reset|eof|reconnect'
```

- Lê 5 minutos e descarta o vídeo (`-f null`). Não mexe no Flussonic nem nos canais.
- Sem nenhuma linha impressa = origem estável nesse período.
- O `grep` sai com código 1 quando não acha nada. Isso é o resultado bom.

## 6. Logs

Ver [03-LOGS.md](03-LOGS.md).

## 7. Distribuição de carga entre processadores (NUMA)

| Comando | Mostra |
|---|---|
| `lscpu -e` | Cada CPU, o nó NUMA (`NODE`) e o núcleo físico (`CORE`). |
| `cat /sys/bus/pci/devices/0000:03:00.0/numa_node` | Nó NUMA da placa de rede. `-1` = a placa-mãe não informa. |
| `systemctl is-active irqbalance` | Se o serviço que espalha as interrupções está ligado. |
| `cat /proc/sys/kernel/numa_balancing` | `1` = balanceamento automático do kernel ligado. |
| `grep -E 'enp3s0\|enp4s0' /proc/interrupts` | Interrupções de cada fila da placa de rede, por CPU. |

Como ler `/proc/interrupts`: ver [CASO-003](casos/CASO-003-verano-numa.md).
