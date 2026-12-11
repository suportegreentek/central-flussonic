# CASO-003 — Verano Stay: suspeita de carga presa num só processador (NUMA)

| Item | Valor |
|---|---|
| Data | 2026-12-10 |
| Hotel | Verano Stay (host `veranostay`) |
| Origem da suspeita | Fornecedor do canal (conversa no WhatsApp) |
| Resultado | Suspeita **não confirmada**. Carga já distribuída. Nada a fazer. |

## 1. A suspeita

Servidores com dois processadores físicos têm dois nós NUMA. Cada placa PCIe (rede) fica ligada a um processador.
A suspeita: todo o tráfego de rede cai no processador da placa, que fica sobrecarregado, e o outro fica parado.

## 2. Hardware encontrado

| Item | Valor |
|---|---|
| Servidor | HP (drivers `hpsa`, `hpilo`), plataforma Intel antiga |
| Processadores | 2 sockets, 4 núcleos físicos cada, sem Hyper-Threading |
| NUMA 0 | CPUs 0, 2, 4, 6 |
| NUMA 1 | CPUs 1, 3, 5, 7 |
| Rede | 4 portas Broadcom BCM5709 Gigabit (`enp3s0f0`, `enp3s0f1`, `enp4s0f0`, `enp4s0f1`), 8 filas cada |

## 3. Passos e resultados

| Passo | Comando | Resultado | Leitura |
|---|---|---|---|
| 1 | `lscpu -e` | Coluna `NODE`: pares = 0, ímpares = 1 | Dois nós NUMA. |
| 2 | `cat /sys/bus/pci/devices/0000:03:00.0/numa_node` (e as outras 3 portas) | `-1` nas quatro | A placa-mãe não informa o nó. Não dá para confirmar a ligação por aqui. |
| 3 | `systemctl is-active irqbalance; systemctl is-enabled irqbalance` | `active`, `enabled` | O serviço que espalha interrupções está ligado. |
| 4 | `cat /proc/sys/kernel/numa_balancing` | `1` | Balanceamento automático do kernel ligado. |
| 5 | `grep -E 'enp3s0\|enp4s0' /proc/interrupts` | Valores altos em todas as 8 colunas de CPU (ver 4) | Interrupções distribuídas nos dois nós. |
| 6 | `ps aux --sort=-%cpu \| head` | `streamer` (Flussonic) com 596 % de CPU | Usa cerca de 6 núcleos ao mesmo tempo. Não está preso a um nó. |

## 4. Como ler `/proc/interrupts`

```
            CPU0       CPU1       CPU2  ...  CPU7
  73:   64411756 1966707155  398053424  ... 2236615121   PCI-MSI ...  enp3s0f0-1
```

1. Cada linha é uma fila da placa de rede (`enp3s0f0-0` a `enp3s0f0-7`).
2. Cada coluna é uma CPU (0 a 7).
3. O número é quantas interrupções aquela CPU atendeu daquela fila desde que o servidor ligou.
4. Uma fila ter uma CPU com número bem maior é normal. Cada fila tem uma CPU preferida.
5. O que importa é o conjunto: as filas pesadas estão em CPUs pares (NUMA 0) **e** ímpares (NUMA 1).
6. Se tudo estivesse num nó só, as colunas ímpares (ou as pares) estariam quase vazias. Não é o caso.

## 5. Conclusão

- **[C]** As interrupções de rede já estão espalhadas nos dois nós NUMA, pelo `irqbalance`.
- **[C]** O Flussonic usa vários núcleos ao mesmo tempo.
- Não é preciso `numactl` nem afinidade manual.
- Este assunto não tem relação com o defeito do HBO (CASO-001 e CASO-002).
