# Aprendizado Flussonic — Como usar

Material de estudo e consulta para diagnosticar servidores Flussonic dos hotéis.
Escrito em frases curtas, uma ideia por frase, passos numerados (estilo ATA 100 / linguagem técnica simplificada).

## Capítulos

| Arquivo | Conteúdo |
|---|---|
| [01-CONCEITOS.md](01-CONCEITOS.md) | O que é stream, input, push, protocolo, trilha. Vocabulário mínimo. |
| [02-COMANDOS.md](02-COMANDOS.md) | Comandos úteis. O que cada um mostra. Quando usar. |
| [03-LOGS.md](03-LOGS.md) | Onde ficam os logs. O que procurar. O que é ruído. |
| [casos/](casos/) | Casos reais de diagnóstico, passo a passo, com a conclusão. |

## Casos registrados

| Caso | Hotel | Sintoma | Causa encontrada |
|---|---|---|---|
| [CASO-001](casos/CASO-001-trianon-admin-offline.md) | Trianon Paulista (Flussonic 21.10) | Painel web em "Offline mode" | Canal HBO traz trilha `scte27`. O 21.10 não sabe mostrar essa trilha e o painel quebra. |
| [CASO-002](casos/CASO-002-verano-hbo-reconexao.md) | Verano Stay (Flussonic 23.01) | HBO conecta e desconecta a cada poucos segundos | Entrada `m4s://` do HBO instável. Troca para `tshttp://` resolveu. |
| [CASO-003](casos/CASO-003-verano-numa.md) | Verano Stay | Suspeita de sobrecarga num só processador (NUMA) | Não confirmada. Carga já distribuída. Nada a fazer. |

## Marcas de confiança

Cada fato importante leva uma marca. A marca diz de onde vem o fato.

| Marca | Significado |
|---|---|
| **[M]** | Confirmado no manual oficial (`docs/fms_en.pdf`, página do PDF indicada). |
| **[C]** | Observado em campo, nos nossos servidores. Funciona, mas o manual não descreve. |
| **[H]** | Hipótese. Faz sentido com as evidências, mas não foi provada. |

Regra do projeto (`REGRAS.md`, regra 3): fato de plataforma só vale como certo com o manual oficial.
Fórum e "ouvi dizer" não confirmam nada.

## Regras de segurança destes documentos

1. Não escreva senhas, tokens ou chaves aqui. Use `<SENHA>`, `<TOKEN>`, `<HOST>`.
2. Antes de colar log num documento ou numa conversa, apague tokens (`token=...`) e o parâmetro `fluadmin=...` (é usuário e senha em Base64).
3. Antes de editar a configuração de um servidor, faça cópia de segurança. Ver [02-COMANDOS.md](02-COMANDOS.md), seção 3.
4. Reiniciar o serviço derruba todos os canais do hotel. Prefira `reload` ou reiniciar só o canal.

## Como acrescentar um caso novo

1. Copie a estrutura de um caso existente.
2. Numere em sequência: `CASO-004-<hotel>-<assunto>.md`.
3. Preencha: sintoma, ambiente, passos (com o resultado de cada um), conclusão, estado final, lições.
4. Marque cada fato com [M], [C] ou [H].
5. Acrescente a linha na tabela "Casos registrados" acima.
