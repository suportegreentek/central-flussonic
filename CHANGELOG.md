# CHANGELOG

Mais recente no topo. Formato de cada entrada em `REGRAS.md` (seção 2.3).

## Tabela de versões

| Versão | Data | Resumo |
|---|---|---|
| 0.18.1 | 2026-12-11 | Canais: barra e seletores escondidos no "Ajustar à tela" (faixa fina com a CDN e botão de expandir); falha de decodificação refeita em fila |
| 0.18.0 | 2026-12-11 | CDNs: campo próprio "Token das miniaturas" (separado da senha), enviado em ?token= no preview.mp4 |
| 0.17.5 | 2026-12-11 | Canais: fusão suave (600 ms) entre o quadro antigo e o novo |
| 0.17.4 | 2026-12-11 | Canais: corrige erro createImageBitmap (quadro guardado em canvas) |
| 0.17.3 | 2026-12-11 | Canais: todas as miniaturas atualizam juntas (busca em lote, tela pintada de uma vez) |
| 0.17.2 | 2026-12-11 | Canais: "Ajustar à tela" preenche a janela; título repetido mostra o nome; estado em bolinha |
| 0.17.1 | 2026-12-11 | Canais: sem piscar nem pular (canvas), quadros colados estilo DVR, opção "Ajustar à tela" |
| 0.17.0 | 2026-12-11 | Tela Canais (`/canais`): mosaico de miniaturas ao vivo por CDN; liberado `preview.mp4` nos canais da main |
| 0.16.0 | 2026-12-11 | CDNs: lista de streams ao vivo e reinício de canal, com flag de somente leitura |
| 0.15.0 | 2026-12-11 | Guia CDNs: disponibilidade por HTTP e leitura opcional dos streams, somente leitura |
| 0.14.19 | 2026-12-11 | Modo TV: barra de contagem desliza fluida (transição CSS) |
| 0.14.18 | 2026-12-11 | Modo TV: bloco do relógio claro e barra escura (invertido) |
| 0.14.17 | 2026-12-11 | Modo TV: "tic" sonoro quando um hotel fica offline; botão Som |
| 0.14.16 | 2026-12-11 | Modo TV ajustado: totais com largura do texto, sem cortar "check" e "streams com problema" |
| 0.14.15 | 2026-12-11 | Modo TV: bloco do relógio vira o primeiro da esquerda; setinha volta ao canto direito |
| 0.14.14 | 2026-12-11 | Modo TV ajustado: "check" do quinto bloco não corta; setinha vai para a esquerda |
| 0.14.13 | 2026-12-11 | Modo TV: quinto bloco com relógio, último check e barra até a próxima busca |
| 0.14.12 | 2026-12-11 | Modo TV: laranja diz "X com problema de Y"; selo de ignorado só com o número |
| 0.14.11 | 2026-12-11 | Modo TV: selo "N!" de ignorado alinhado embaixo à direita |
| 0.14.10 | 2026-12-11 | Modo TV: piscada do offline em neon (brilho rosa-vermelho) no lugar da moldura branca |
| 0.14.9 | 2026-12-11 | Modo TV: piscada do vermelho (offline) mais forte que a do laranja |
| 0.14.8 | 2026-12-11 | Modo TV: selo de ignorado encurtado para "N!" |
| 0.14.7 | 2026-12-11 | Modo TV ajustado: selo amarelo "ignorado" volta a aparecer |
| 0.14.6 | 2026-12-11 | Modo TV: aviso de canal ignorado vira selo amarelo; nome em cima com todo o espaço, contadores embaixo |
| 0.14.5 | 2026-12-11 | Modo TV: barra escondida por setinha no "Ajustar à tela"; "N com problema"; piscar por número de problemas |
| 0.14.4 | 2026-12-11 | Modo TV "Ajustar à tela": barra do topo compacta, cantos retos, espaço menor entre blocos |
| 0.14.3 | 2026-12-11 | Modo TV "Ajustar à tela": bloco não corta mais selo e detalhe (letra medida contra o estouro) |
| 0.14.2 | 2026-12-11 | Modo TV: botão "Ajustar à tela" (todos os hotéis sem rolar) e "!" amarelo no bloco verde com canal ignorado |
| 0.14.1 | 2026-12-11 | Telas em navegador de TV: API pedida sem as credenciais do endereço, fuso com reserva, aviso com o erro real |
| 0.14.0 | 2026-12-11 | Gráficos e Modo TV no estilo Grafana; períodos 1 h, 24 h, 7 d, 30 d e Tudo; estado de cada hotel no tempo |
| 0.13.0 | 2026-12-11 | Tela Gráficos (`/graficos`): tendência, horário, rankings, resultado do reinício e tempo offline |
| 0.12.0 | 2026-12-11 | Modo TV: mosaico de todos os hotéis em tela própria (`/tv`) |
| 0.11.3 | 2026-12-11 | Versão visível no topo do painel; regras 9 e 10 no REGRAS.md |
| 0.11.2 | 2026-12-11 | Marcação `[Campo]` para fatos vistos em servidor real e ausentes do manual |
| 0.11.1 | 2026-12-11 | Fonte com erro: espera o dobro, reinicia uma vez e avisa "problema do fornecedor" |
| 0.11.0 | 2026-12-11 | API degradada (lista 5xx) não vira servidor offline; fonte com erro é problema; perfil legacy fora do automático; pasta aprendizado/ |
| 0.6.0 | 2026-11-07 | Ignorar stream com problema conhecido (sem contagem, alerta ou reinício) |
| 0.5.0 | 2026-11-07 | Visão geral com servidores recolhidos e contador de problemas |
| 0.4.0 | 2026-11-07 | Importação de hotéis por CSV; campo Hotel removido (nome = hotel) |
| 0.3.0 | 2026-11-07 | Editar servidores e canais; título do stream em eventos, evidências e notificações |
| 0.2.5 | 2026-11-07 | Telegram: erro do teste mostra o motivo; assunto do e-mail com marca Greentek |
| 0.2.4 | 2026-11-07 | Correção: `app/version.py` tinha sido gravado vazio na 0.2.3 |
| 0.2.3 | 2026-11-07 | Documentação reorganizada no esquema de capítulos (ATA 100 adaptado) |
| 0.2.2 | 2026-11-07 | Regra 5 do REGRAS.md esclarecida (marca de terceiros só como referência) |
| 0.2.1 | 2026-11-07 | Nome do fabricante volta como referência (não como marca do painel) |
| 0.2.0 | 2026-11-07 | Interface refeita conforme DESIGN.md: tokens Greentek, mobile-first, marca única |
| 0.1.0 | 2026-11-07 | Versão beta inicial: monitoramento, reinício automático/manual, evidências, versão visível |

## [0.18.1] — 2026-12-11

**O que:** em `/canais`, no tamanho "Ajustar à tela" a barra superior e os seletores ficam escondidos, como no Modo TV. Sobra uma faixa fina no topo com o nome da CDN e o botão ▾ para expandir. Quando o vídeo da miniatura falha ao decodificar (TV), o canal é refeito um por vez no fim do ciclo e a mensagem mostra o código do erro do navegador.

**Por quê:** na TV alguns canais mostravam "Não foi possível ler o vídeo da miniatura" (hipótese [H]: poucos decodificadores de vídeo na TV com 3 buscas ao mesmo tempo) e a barra tirava espaço da grade.

**Arquivos:** `static/canais.html`, `CHANGELOG.md`, `app/version.py`.

**Como testar:** abrir `/canais` (padrão "Ajustar à tela"): só a faixa aparece. ▾ abre a barra, ▴ fecha. Escolher outro tamanho mostra a barra sempre.

**Commit:** 0.18.1

## [0.18.0] — 2026-12-11

**O que:** a CDN ganha o campo "Token das miniaturas", separado de usuário e senha. A central envia o valor em `?token=` ao buscar o `preview.mp4`.

**Por quê:** o Maicon vai restringir as miniaturas da main com token. Antes só existia "Senha ou token" para a API, que é outra coisa.

**Arquivos:** `app/db.py` (coluna `preview_token_enc`), `app/main.py` (campo, gravação criptografada, envio na busca), `static/index.html` (campo no formulário da CDN), `tests/test_monitor.py`.

**Como testar:** editar a CDN, preencher o token, abrir `/canais`. Em branco ao editar mantém o token atual. A API nunca devolve o token (só `has_preview_token`). Para apagar o token ainda é preciso recriar a CDN.

**Commit:** 0.18.0

## [0.17.5] — 2026-12-11
**O que:** na tela Canais, ao chegar o quadro novo, ele aparece por fusão (opacidade 0 a 1, 600 ms) sobre o quadro antigo, em todas as miniaturas ao mesmo tempo. Cada quadro tem um segundo `<canvas>` por baixo com a imagem anterior. A primeira imagem e `prefers-reduced-motion` não têm fusão.
**Por quê:** pedido do Maicon: o corte seco de todas as imagens de uma vez quebrava a continuidade para quem olha.
**Arquivos:** `static/canais.html`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** `/canais`: as imagens trocam por fusão suave, juntas, sem piscar.
**Commit:** anterior `da3be82`.

## [0.17.4] — 2026-12-11
**O que:** na tela Canais, o quadro de cada miniatura passa a ser guardado num `<canvas>` fora da tela (copiado com `drawImage` logo que o vídeo carrega), no lugar de `createImageBitmap`.
**Por quê:** erro visto pelo Maicon nos quadros: `InvalidStateError: Failed to execute 'createImageBitmap' on 'Window': The image source is not usable.` (o `<video>` de 1 quadro nem sempre serve de fonte para `createImageBitmap`).
**Arquivos:** `static/canais.html`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** `/canais`: sem erro nos quadros e todos trocam juntos.
**Commit:** anterior da 0.17.3.

## [0.17.3] — 2026-12-11
**O que:** na tela Canais, as miniaturas deixam de atualizar uma a uma. A cada intervalo, a página busca todos os quadros (3 por vez, como antes), guarda cada um em memória (`ImageBitmap`) e só quando termina pinta todos os canvas de uma vez. Falha de um canal não segura os outros: mostra o motivo no quadro e mantém a imagem anterior. O próximo ciclo conta a partir do fim do anterior.
**Por quê:** pedido do Maicon: "todas as miniaturas atualizem juntas; se for muita requisição, fazer o fetch separado e depois atualizar a tela toda de uma vez".
**Arquivos:** `static/canais.html`, `app/version.py`, `CHANGELOG.md`, `DOCUMENTACAO.md`.
**Como testar:** `/canais` com várias miniaturas: todas trocam no mesmo instante, sem escalonar.
**Commit:** anterior `78e30c7`.

## [0.17.2] — 2026-12-11
**O que:** "Ajustar à tela" agora ocupa a janela inteira (colunas e linhas escolhidas para a imagem 16:9 ficar a maior possível; sobra só barra preta). Canais com o mesmo título (ex.: DW-EN e DW-ES) mostram o nome técnico. Estado `running` vira uma bolinha verde; só o que foge disso aparece em texto.
**Por quê:** revisão do alinhamento pedida pelo Maicon: sobrava espaço embaixo e a legenda repetia "running" em todo quadro.
**Arquivos:** `static/canais.html`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** `/canais` em tela cheia e em janela estreita: sem rolagem, sem espaço vazio embaixo.
**Commit:** anterior `8951124`.

## [0.17.1] — 2026-12-11
**O que:** na tela Canais, a miniatura nova é decodificada fora da tela e pintada num `<canvas>`, então o quadro antigo fica até o novo estar pronto (antes o `<video>` voltava a preto a cada troca). A ordem dos quadros é fixa por nome (antes a lista reordenava por problema a cada 60 s e o layout pulava). Quadros colados, sem espaço nem margem, legenda sobre a imagem, borda laranja/vermelha por dentro. Novo tamanho "Ajustar à tela" (padrão): escolhe as colunas para todos os canais caberem sem rolar.
**Por quê:** pedido do Maicon: tela piscava e mexia no layout; aproveitar melhor o espaço como num DVR.
**Arquivos:** `static/canais.html`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** `/canais`: ao atualizar, os quadros não piscam nem trocam de lugar; trocar o tamanho para "Ajustar à tela" e redimensionar a janela.
**Commit:** anterior `51ab19a`.

## [0.17.0] — 2026-12-11
**O que:** nova tela `/canais` (botão "Canais" ao lado de Gráficos): escolhe a CDN, mostra um quadro por canal com a miniatura (`preview.mp4`, 1 quadro de vídeo) atualizada a cada 5/10/30/60 s, estado do canal e tamanho dos quadros. Falha de imagem mostra o motivo no quadro. Busca no máximo 3 miniaturas ao mesmo tempo e para quando a aba está oculta. Rota `GET /api/cdns/{id}/preview/{canal}` repassa o MP4 (a CDN não é consultada pelo navegador).
**Operação na CDN main (ordem do Maicon, 2026-12-11):** 25 canais tinham `protocols` com `whitelist: true` sem `mp4`, e o `preview.mp4` respondia `protocol disabled`. Acrescentado `"mp4": true` em cada um pela API v3 (`PUT /streamer/api/v3/streams/{nome}`), conferido canal a canal (todos continuaram `running`). Backup das configs antigas: `/root/backup-main-streams-20261211-1933.json` (no CT). A chave `mp4` vem do schema da própria API [Campo]; `jpeg` sozinha não bastou.
**Por quê:** pedido do Maicon: painel de miniaturas estilo DVR com pouco consumo.
**Pendências conhecidas:** `TCPIPOCA` responde 404 e `SEXPRIVE`/`SEXYHOT` respondem 403 (restrição própria); o painel mostra o motivo. A miniatura é aberta (sem token) até o Maicon restringir.
**Arquivos:** `app/main.py`, `static/canais.html`, `static/index.html`, `tests/test_monitor.py`, `app/version.py`, `DOCUMENTACAO.md`.
**Como testar:** `pytest`; abrir `/canais`, escolher a main: quadros com imagem e legenda; trocar o intervalo.
**Commit:** anterior `0479302`.

## [0.16.0] — 2026-12-11
**O que:** na guia CDNs, botão "Streams" lista os streams da CDN ao vivo (estado, bitrate, atraso, problema). Nova flag por CDN "Somente leitura" (padrão ligada). Desligada, aparece o botão "Reiniciar" em cada stream, com confirmação. Reinício gera `manual_restart` e evidência, com servidor "CDN nome" (sem misturar com hotéis). Rota `POST /api/cdns/{id}/streams/restart` recusa (403) CDN somente leitura.
**Por quê:** pedido do Maicon: usuário de visualização ou de escrita por CDN.
**Arquivos:** `app/db.py` (coluna `cdns.read_only`), `app/main.py`, `static/index.html`, `tests/test_monitor.py`, `app/version.py`, `DOCUMENTACAO.md`.
**Como testar:** `pytest`; editar uma CDN com usuário e senha, abrir "Streams"; com a flag desligada, reiniciar um canal.
**Commit:** anterior `7e199bd`.

## [0.15.0] — 2026-12-11
**O que:** nova guia **CDNs**. Cada CDN (endereço, porta, protocolo) é testada a cada coleta por HTTP: qualquer resposta (até 401/404) = online; sem resposta = offline, com tempo de resposta. Com usuário/senha (ou token), lê também os streams e mostra quantos e quantos com problema. Eventos `cdn_offline` (alerta, notifica) e `cdn_online`.
**Por quê:** pedido do Maicon: monitorar main.gt.tv.br:9753, a/b/c/gs1/gs2.gt.tv.br:8080. Só uma tem usuário de escrita; as demais são só leitura, então a guia nunca reinicia stream nem usa SSH.
**Arquivos:** `app/db.py` (tabela `cdns`), `app/monitor.py` (`poll_cdns`), `app/main.py` (`/api/cdns`), `static/index.html`, `tests/test_monitor.py`, `app/version.py`, `DOCUMENTACAO.md`.
**Como testar:** `pytest`; na guia CDNs cadastrar uma CDN e conferir Online e o tempo em até 1 ciclo (30 s); apontar para porta errada e ver Offline e o evento.
**Commit:** anterior `5815a52`.

## [0.14.19] — 2026-12-11
**O que:** a barra até a próxima busca anda por uma transição CSS linear (`transform: scaleX`) até zero, recomeçando a cada busca, em vez de saltar a cada 250 ms.
**Por quê:** pedido do Maicon: travadinhas.
**Arquivos:** `static/tv.html`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** `/tv`: a barra desliza sem saltos e volta cheia a cada busca.
**Commit:** anterior `3b14165`.

## [0.14.18] — 2026-12-11
**O que:** bloco do relógio com fundo claro e texto escuro; a barra de contagem fica escura sobre trilho cinza (antes: bloco cinza escuro e barra branca).
**Por quê:** pedido do Maicon.
**Arquivos:** `static/tv.html`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** `/tv`: relógio claro, barra escura.
**Commit:** anterior `d621d17`.

## [0.14.17] — 2026-12-11
**O que:** quando uma busca mostra um hotel offline que não estava offline na busca anterior, toca um "tic" curto (beep de 60 ms gerado no navegador, sem arquivo de som). Botão "Som ligado/desligado" no topo, escolha salva no navegador (localStorage `tvsom`). A primeira carga da página não apita.
**Por quê:** pedido do Maicon: aviso sonoro para hotel novo offline.
**Limite:** o navegador só libera som depois de uma tecla ou clique na página; sem isso fica mudo. [H] vale para o navegador da TV.
**Arquivos:** `static/tv.html`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** `/tv`, apertar uma tecla, derrubar um hotel de teste: toca o tic. Não testado na TV real.
**Commit:** anterior `097c3f5`.

## [0.14.16] — 2026-12-11
**O que:** no ajustado a linha de totais é flex e cada bloco tem a largura do seu texto (o que sobra é repartido), em vez de 5 colunas iguais.
**Por quê:** foto do Maicon: "check 1…" e "streams com probl…" cortados.
**Arquivos:** `static/tv.html`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** `/tv` ajustado: os 5 totais com texto inteiro.
**Commit:** anterior `01f0b68`.

## [0.14.15] — 2026-12-11
**O que:** o bloco do relógio passa a ser o primeiro dos totais (à esquerda). A setinha volta ao canto superior direito para não cobrir o relógio.
**Por quê:** pedido do Maicon.
**Arquivos:** `static/tv.html`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** `/tv`: relógio à esquerda dos totais.
**Commit:** anterior `b120269`.

## [0.14.14] — 2026-12-11
**O que:** no ajustado o texto do quinto bloco vira "check HH:MM:SS" (sem "último"), com reticências se faltar espaço. A setinha de abrir a barra passa para o canto superior esquerdo, onde não cobre mais o relógio, e a barra aberta reserva espaço à esquerda.
**Por quê:** foto do Maicon: "último chec" cortado e a setinha por cima do bloco do relógio.
**Arquivos:** `static/tv.html`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** `/tv` ajustado.
**Commit:** anterior `b7b8f88`.

## [0.14.13] — 2026-12-11
**O que:** quinto bloco nos totais: hora atual, "último check HH:MM:SS" (última busca que deu certo) e, colada embaixo, uma barra que esvazia durante os 15 s até a próxima busca.
**Por quê:** pedido do Maicon: ver que a tela está viva e quando atualiza.
**Arquivos:** `static/tv.html`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** `/tv`: a hora anda, a barra esvazia em 15 s e volta cheia; ao falhar a busca, o último check fica parado.
**Commit:** anterior `500be12`.

## [0.14.12] — 2026-12-11
**O que:** bloco laranja mostra "3 com problema de 23" (nos dois modos). O selo amarelo de ignorado mostra só o número, sem "!".
**Por quê:** pedido do Maicon: "1 de 23" não deixava claro que era problema.
**Arquivos:** `static/tv.html`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** `/tv`: laranja "3 com problema de 23"; verde com ignorado mostra o número em amarelo.
**Commit:** anterior `33d2588`.

## [0.14.11] — 2026-12-11
**O que:** o selo amarelo "N!" vai para o canto inferior direito do bloco verde.
**Por quê:** pedido do Maicon.
**Arquivos:** `static/tv.html`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** `/tv`: "N!" no canto de baixo à direita.
**Commit:** anterior `819793f`.

## [0.14.10] — 2026-12-11
**O que:** o flash do bloco offline troca a moldura branca por um neon vermelho: filete rosa, brilho interno e halo externo.
**Por quê:** pedido do Maicon: o branco ficou estranho.
**Arquivos:** `static/tv.html`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** `/tv`: o bloco vermelho pisca com brilho neon.
**Commit:** anterior `b624e12`.

## [0.14.9] — 2026-12-11
**O que:** bloco offline pisca 1x por segundo com brilho 2,2x e moldura branca (antes brilho 1,3x). O laranja continua em 1,7x.
**Por quê:** pedido do Maicon: o vermelho chamava menos atenção que o laranja.
**Arquivos:** `static/tv.html`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** `/tv`: o bloco vermelho destaca mais que o laranja.
**Commit:** anterior `fa57019`.

## [0.14.8] — 2026-12-11
**O que:** o selo amarelo de canal ignorado mostra só "1!", "5!" (antes "1 ignorado"). A dica ao passar o mouse continua com o texto completo.
**Por quê:** pedido do Maicon: selo muito grande.
**Arquivos:** `static/tv.html`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** `/tv`: bloco verde com canal ignorado mostra "N!" em amarelo.
**Commit:** anterior `56e4a5d`.

## [0.14.7] — 2026-12-11
**O que:** no "Ajustar à tela" o selo amarelo "N ignorado" não aparecia.
**Por quê:** a regra que esconde o selo de estado nos blocos verde/laranja também escondia o selo de ignorado (mesma classe `.badge`). Agora ela exclui `.ign`.
**Arquivos:** `static/tv.html`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** `/tv` ajustado: bloco verde com canal ignorado mostra o selo amarelo.
**Commit:** anterior `36bd8ed`.

## [0.14.6] — 2026-12-11
**O que:** o "!" amarelo do bloco verde virou um selo só com texto e borda amarela, sem fundo ("1 ignorado"), igual ao selo OFFLINE. Cada bloco tem o nome em cima, ocupando todo o espaço livre (sem limite de 2 linhas no ajustado), e o rodapé (selo, contador de streams e ignorado) colado embaixo. No ajustado a letra parte grande e só encolhe até o nome inteiro caber.
**Por quê:** pedido do Maicon: ler o nome do hotel inteiro sem diminuir a letra e alinhar os textos.
**Arquivos:** `static/tv.html`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** `/tv`, com e sem "Ajustar à tela". Não testado na TV real.
**Commit:** anterior `6d8cced`.

## [0.14.5] — 2026-12-11
**O que:** no "Ajustar à tela" a barra some e fica só uma setinha no canto (▾ abre, ▴ fecha; a barra abre por cima dos blocos). Bloco laranja diz "N com problema" no ajustado. Piscar: vermelho pulsa 1x por segundo; laranja pisca N vezes a cada 60 s (N = streams com problema, máx 60), nos segundos k·60/N. Vale também fora do ajuste.
**Por quê:** pedido do Maicon: mais espaço para os blocos e alerta que mostra a gravidade sem ler.
**Arquivos:** `static/tv.html`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** `/tv`: contar piscadas do bloco laranja em 60 s. Não testado na TV real.
**Commit:** anterior `83bf918`.

## [0.14.4] — 2026-12-11
**O que:** no "Ajustar à tela" a barra do topo fica de uma linha só (sem subtítulo, botões menores), blocos e totais com canto reto, espaço entre blocos de 6 para 3 px, e o texto do detalhe encurta ("1 de 23 streams", "23 streams"; a cor diz o resto) para não truncar.
**Por quê:** pedido do Maicon: blocos maiores e mais legíveis na TV.
**Arquivos:** `static/tv.html`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** `/tv` na TV, "Ajustar à tela".
**Commit:** anterior `d890329`.

## [0.14.3] — 2026-12-11
**O que:** "Ajustar à tela" no navegador da TV (73 hotéis, 10 colunas × 8 linhas): o selo ONLINE aparecia cortado, a linha de detalhe sumia e nomes ficavam truncados. Agora o selo só aparece no offline/desativado, o totalizador fica em linha (sobra altura) e, depois de montar a grade, o script mede se algum bloco estoura e encolhe a letra de 0,5 em 0,5 px até caber.
**Por quê:** foto da TV do Maicon. Causa [H]: o navegador da TV impõe letra mínima, então o selo (0,7 em) e o detalhe ficavam maiores que o calculado e passavam da altura do bloco.
**Arquivos:** `static/tv.html`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** abrir `/tv` na TV, "Ajustar à tela": cada bloco mostra nome e detalhe inteiros. Não testado na TV real.
**Commit:** anterior `019f127`.

## [0.14.2] — 2026-12-11
**O que:** Modo TV ganha o botão "Ajustar à tela". Ligado, calcula colunas, altura dos blocos e tamanho da letra para todos os hotéis caberem na tela sem rolar. Recalcula ao redimensionar, ao entrar em tela cheia e quando o aviso vermelho aparece ou some. A escolha fica salva no navegador (localStorage `tvajuste`). Bloco verde com canal ignorado mostra um "!" amarelo no canto, com a quantidade no texto de ajuda.
**Por quê:** pedido do Maicon: ver todos os hotéis de uma vez na TV, e não esquecer os canais ignorados em hotéis que aparecem como normais.
**Arquivos:** `static/tv.html`, `DOCUMENTACAO.md`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** abrir `/tv`, apertar "Ajustar à tela": todos os hotéis cabem sem barra de rolagem; apertar de novo volta ao normal. Conferido com 73 hotéis de exemplo em 1366×768 e 1920×1080.
**Commit:** anterior `16a09d5`.

## [0.14.1] — 2026-12-11
**O que:** Modo TV, Gráficos e painel pedem a API pelo endereço do servidor (`location.origin`), sem o usuário e a senha que estiverem no endereço da página. Se o navegador não tiver a base de fusos horários, as horas usam o relógio do aparelho em vez de quebrar a tela. O aviso "Sem conexão com a central" aparece só quando a central não responde; outro erro mostra "Erro ao montar a tela (tipo: mensagem)".
**Por quê:** no navegador embutido da TV o Modo TV mostrava "Sem conexão com a central". O aviso cobria qualquer erro do script, não só rede. Os hotéis nem chegaram a aparecer, então a falha foi no `fetch`. Suspeita [H]: endereço aberto como `http://usuario:senha@IP:8000/tv`. Navegador baseado em Chrome recusa `fetch` relativo numa página com credenciais no endereço (TypeError). Reserva do fuso: navegador de TV pode não ter America/Sao_Paulo. O aviso agora traz o texto do erro.
**Arquivos:** `static/tv.html`, `static/graficos.html`, `static/index.html`, `DOCUMENTACAO.md`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** `pytest -q`. Abrir `/tv` no navegador da TV: deve carregar ou mostrar o erro real no aviso vermelho.
**Commit:** anterior `28649eb`.

## [0.14.0] — 2026-12-11
**O que:** Gráficos e Modo TV refeitos no estilo Grafana (tema escuro, cores fortes, degradês, fora dos tokens do DESIGN.md por decisão do Maicon; exceção anotada no DESIGN.md 4.8). Gráficos: períodos 1 h, 24 h, 7 dias, 30 dias e Tudo, cada um com seu tamanho de ponto; stats com fundo colorido; medidores de disponibilidade e de reinício resolvido; novo gráfico de hotéis offline; novo painel "Estado de cada hotel ao longo do período" (uma linha por hotel, uma célula por ponto); rankings em barra com degradê; `/graficos#7d` abre já no período. Modo TV: blocos e totais com fundo na cor do estado, offline pulsando. `GET /api/stats` passa a receber `periodo` no lugar de `dias`, com contagens agrupadas no SQLite (30 dias: de ~3,7 s para ~1,2 s no CT).
**Por quê:** pedido do Maicon: painel com cara de dashboard Grafana, cores e destaques próprios, e gráficos por hora, dia, 7 d, 30 d e total. Total = tudo o que está guardado: os eventos são apagados depois de 90 dias (`events_retention_days`); hoje há 34 dias.
**Arquivos:** `app/stats.py`, `app/main.py`, `static/graficos.html`, `static/tv.html`, `tests/test_monitor.py`, `DESIGN.md`, `DOCUMENTACAO.md`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** `pytest -q` (36 passam; teste do cálculo cobre baldes de 7d, 1h e Tudo). Abrir `/graficos`, trocar os períodos, passar o mouse nos gráficos e nas células do estado por hotel; abrir `/tv`. Conferido em 360, 768, 1280 e 1920 px com os números reais do CT (lidos sem alterar nada).
**Commit:** anterior `4480f70`.

## [0.13.0] — 2026-12-11
**O que:** nova tela Gráficos em `/graficos`, no estilo de painéis do Grafana, com período de 7 ou 30 dias: totais com mini-gráfico, problemas/reinícios/quedas por dia, problemas por hora do dia, hotéis com mais problemas/reinícios/quedas, resultado do reinício automático (geral e por hotel) e tempo offline por hotel. Novo `GET /api/stats`. Links para a tela no painel e no Modo TV.
**Por quê:** pedido do Maicon: gráficos úteis para a visão dos hotéis. Os dados reais mostraram que o reinício automático resolve só ~40% das vezes e que há pico de problemas à meia-noite.
**Arquivos:** `static/graficos.html` (novo), `app/stats.py` (novo), `app/main.py`, `static/tv.html`, `static/index.html`, `tests/test_monitor.py`, `DOCUMENTACAO.md`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** `pytest -q` (36 passam; teste novo do cálculo com eventos conhecidos). Abrir `http://IP:8000/graficos`, trocar 7/30 dias, passar o mouse nos gráficos. Conferido em 360, 768, 1280 e 1920 px com os números reais do CT (lidos sem alterar nada).
**Commit:** anterior `2239d18`.

## [0.12.0] — 2026-12-11
**O que:** nova tela Modo TV em `/tv` (botão "Modo TV" no topo do painel): totais no topo e um bloco por hotel com estado e contagem de problemas, problemas e offline primeiro, letra grande, tela cheia, atualização a cada 15 s e aviso vermelho quando a central para de responder. Clicar num bloco abre o painel já no hotel (`/#srv=ID`). Topo do painel passa a quebrar linha no celular.
**Por quê:** pedido do Maicon: visão ampla dos hotéis para deixar num monitor.
**Arquivos:** `static/tv.html` (novo), `static/index.html`, `app/main.py`, `tests/test_monitor.py`, `DOCUMENTACAO.md`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** `pytest -q` (35 passam; o teste de versão cobre `/tv`). Abrir `http://IP:8000/tv`; derrubar a central e ver o aviso em até 15 s. Conferido em 360, 768 e 1280 px com `tools/fake_flussonic.py`.
**Commit:** anterior `21c0aa3`.

## [0.11.3] — 2026-12-11
**O que:** a versão aparece também no topo do painel (`v0.11.3`, ao lado do carimbo de hora). REGRAS.md ganha a regra 9 (produção só com "sim" explícito, dado antes) e a regra 10 (marcas `[C]`, `[Campo]`, `[H]`).
**Por quê:** a versão estava só no rodapé, no fim de uma página longa, e o Maicon não a viu. As regras vêm de dois erros desta sessão (sincronizar o CT sem "sim"; `source_error` marcado como confirmado sem estar no manual).
**Arquivos:** `static/index.html`, `REGRAS.md`, `DOCUMENTACAO.md`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** abrir o painel: o topo mostra `v0.11.3`. `curl -I http://IP:8000/health` mostra `X-Greentek-Versao: 0.11.3`.
**Commit:** anterior `b2962d3`.

## [0.11.2] — 2026-12-11
**O que:** comentários e DOCUMENTACAO passam a marcar `source_error`, o 500 da lista no 21.10 e o 404 do `/flussonic/api/media` como `[Campo]` (visto em servidor real), e não `[C]`.
**Por quê:** regra 3 do REGRAS.md: fato de plataforma só vale como confirmado com documentação oficial. `source_error` não aparece no manual.
**Arquivos:** `app/adapters/base.py`, `app/adapters/profiles.py`, `app/monitor.py`, `DOCUMENTACAO.md`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** `pytest -q` (35 passam); só comentários e texto mudaram.
**Commit:** anterior `5e11d6b`.

## [0.11.1] — 2026-12-11
**O que:** quando o único problema do stream é `source_error`, a central espera o dobro de verificações antes de reiniciar, reinicia uma vez e, se a fonte continuar com erro, suspende o reinício automático e emite `supplier_problem` ("provável problema do fornecedor").
**Por quê:** reinício não resolve fonte ruim do fornecedor e derruba o canal à toa; pedido do Maicon.
**Arquivos:** `app/monitor.py`, `tests/test_monitor.py`, `DOCUMENTACAO.md`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** `pytest -q` (35 passam), em especial `test_fonte_com_erro_reinicia_uma_vez_depois_avisa_fornecedor_e_para`.
**Commit:** anterior `ad69f95`.

## [0.11.0] — 2026-12-11
**O que:** (1) se a lista de streams da API v3 responde 5xx, o servidor continua online e a central lê canal por canal (evento `api_degraded`/`api_recovered`); (2) `stats.source_error` preenchido passa a ser motivo de problema; (3) modo automático não tenta mais o perfil `legacy`; (4) entra a pasta `aprendizado/` (conceitos, comandos, logs e casos Trianon/Verano).
**Por quê:** no Trianon 21.10 a legenda `scte27` do HBO fazia a lista dar 500 e o servidor parecia offline; no Verano o HBO oscilava e a central não via, pois o stream estava `alive`. `/flussonic/api/media` deu 404 nos dois servidores.
**Arquivos:** `app/adapters/base.py`, `app/adapters/profiles.py`, `app/monitor.py`, `tests/test_monitor.py`, `DOCUMENTACAO.md`, `aprendizado/`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** `pytest -q` (34 passam). Em campo: num servidor cuja lista dá 500, o servidor aparece online com aviso "API degradada" e os canais continuam sendo lidos.
**Commit:** anterior `801bcac`.

## [0.10.2] — 2026-11-21
**O que:** confirmado em servidor real que o Streamer 23.01 reinicia stream por `GET /flussonic/api/stream_restart/{nome}` (200 `true`), o mesmo do 21.10; o `POST /streamer/api/v3/streams/{nome}/restart` dá 404 no 23.01. Perfil e documentação atualizados.
**Por quê:** teste do Maicon com curl no servidor 23.01; a hipótese anterior estava errada. Nenhuma mudança de comportamento: o caminho que funciona já era o primeiro da lista.
**Arquivos:** `app/adapters/profiles.py`, `DOCUMENTACAO.md`, `docs/DISCOVERY.md`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** `curl -u USUARIO:SENHA http://IP/flussonic/api/stream_restart/NOME` responde `true`; `curl -I http://IP:8000/health` mostra `X-Greentek-Versao: 0.10.2`.
**Commit:** a preencher na próxima entrada

## [0.10.1] — 2026-11-07
**O que:** a atualização automática da Visão geral não faz mais a tela pular nem perder o foco: não redesenha quando nada mudou, mantém a rolagem e o foco quando muda, e espera enquanto há digitação ou diálogo aberto.
**Por quê:** relato do Maicon: ao atualizar um dado a tela pulava e o foco mudava.
**Arquivos:** `static/index.html`, `DOCUMENTACAO.md`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** abrir um servidor com vários streams, rolar para baixo e focar um botão; aguardar a atualização de 15 s (ou provocar uma mudança) e ver que a posição e o foco ficam; `curl -I http://IP:8000/health` mostra `X-Greentek-Versao: 0.10.1`.
**Commit:** 5cdf818

## [0.10.0] — 2026-11-07
**O que:** dentro do servidor expansível da Visão geral: link "Abrir interface web" (protocolo://endereço:porta), botão "Editar servidor" e a caixa de reinício automático que liga/desliga ali mesmo.
**Por quê:** pedido do Maicon.
**Arquivos:** `static/index.html`, `DOCUMENTACAO.md`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** abrir um servidor na Visão geral, clicar no link, marcar/desmarcar o reinício automático e conferir em Servidores; `curl -I http://IP:8000/health` mostra `X-Greentek-Versao: 0.10.0`.
**Commit:** 5e57a77

## [0.9.1] — 2026-11-07
**O que:** stream desativado no servidor (campo `disabled`) deixa de ser tratado como erro: não gera problema, alerta nem reinício, e aparece com o selo "Desativado".
**Por quê:** relato do Maicon: streams desativados eram vistos como erro (sem bitrate).
**Arquivos:** `app/adapters/base.py`, `app/monitor.py`, `static/index.html`, `tests/test_monitor.py`, `DOCUMENTACAO.md`, `app/version.py`.
**Como testar:** `python -m pytest -q` (31 testes); na Visão geral um stream desativado mostra "Desativado"; `curl -I http://IP:8000/health` mostra `X-Greentek-Versao: 0.9.1`.
**Commit:** c5ec9db

## [0.9.0] — 2026-11-07
**O que:** o endereço do servidor deixa de ser uma URL única e passa a ter três campos: protocolo (http/https), endereço (IP ou nome) e porta. Vale no formulário, na lista (coluna Porta), na API (`scheme`, `host`, `port`) e na importação (colunas `endereco`, `porta`, `protocolo`; a coluna `url` antiga continua aceita). Servidores já cadastrados são migrados automaticamente.
**Por quê:** pedido do Maicon (porta junto da URL dificultava editar e importar).
**Arquivos:** `app/endpoint.py` (novo), `app/main.py`, `app/db.py`, `app/importer.py`, `app/ssh.py`, `static/index.html`, `tests/test_monitor.py`, `DOCUMENTACAO.md`, `README.md`, `app/version.py`.
**Como testar:** `python -m pytest -q` (30 testes); abrir Servidores, editar um e ver protocolo/endereço/porta separados; importar o modelo novo; `curl -I http://IP:8000/health` mostra `X-Greentek-Versao: 0.9.0`.
**Commit:** 3dd6e94

## [0.8.0] — 2026-11-07
**O que:** acesso SSH por servidor (porta, usuário, senha) e SSH padrão em Configurações; o do servidor sobrescreve o padrão. Na Visão geral, cada servidor ganha "Testar SSH", "Reiniciar serviço Flussonic" e "Reiniciar servidor" (com confirmação). Importação aceita `ssh_porta`, `ssh_usuario`, `ssh_senha`. Senhas SSH criptografadas e nunca devolvidas pela API. Ações e falhas registradas em Eventos.
**Por quê:** pedido do Maicon, para reiniciar o serviço ou o servidor quando o reinício do stream não resolve.
**Arquivos:** `app/ssh.py` (novo), `app/main.py`, `app/db.py`, `app/importer.py`, `static/index.html`, `requirements.txt` (asyncssh), `tests/test_monitor.py`, `DOCUMENTACAO.md`, `app/version.py`.
**Como testar:** `pip install -r requirements.txt` e `python -m pytest -q` (26 testes); em Configurações salvar o SSH padrão; na Visão geral abrir um servidor e usar "Testar SSH"; `curl -I http://IP:8000/health` mostra `X-Greentek-Versao: 0.8.0`.
**Commit:** b51937b

## [0.7.1] — 2026-11-07
**O que:** o selo "Ignorado" e os contadores "N ignorado(s)" (resumo e cabeçalho do servidor) passam de azul para amarelo.
**Por quê:** stream ignorado precisa de ajuste depois; o amarelo chama a atenção para isso. Pedido do Maicon.
**Arquivos:** `static/index.html`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** ignorar um stream na Visão geral e conferir o selo amarelo; `curl -I http://IP:8000/health` mostra `X-Greentek-Versao: 0.7.1`.
**Commit:** b9ad853

## [0.7.0] — 2026-11-07
**O que:** notificações agrupadas: os alertas de cada ciclo saem juntos no fim; mais de 3 do mesmo tipo viram uma mensagem-resumo agrupada por título do stream, com a lista de hotéis. A recuperação do stream (`recovered`) passa a ser avisada.
**Por quê:** com 70+ hotéis, uma fonte compartilhada que falha geraria dezenas de mensagens. Pedido do Maicon.
**Arquivos:** `app/notify.py`, `app/monitor.py`, `tests/test_monitor.py`, `DOCUMENTACAO.md`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** `python -m pytest -q` (23 testes); `curl -I http://IP:8000/health` mostra `X-Greentek-Versao: 0.7.0`.
**Commit:** bc031c5

## [0.6.1] — 2026-11-07
**O que:** quando o envio de um alerta falha (Telegram fora do ar, limite de envios, rede), a central tenta de novo uma vez após 2 s e, se falhar, registra o evento `notify_error` em Eventos, com o canal e o motivo.
**Por quê:** um stream foi reiniciado e nenhum alerta chegou ao Telegram. O erro de envio só ia para o log do serviço e o alerta sumia sem rastro na tela.
**Arquivos:** `app/notify.py`, `tests/test_monitor.py`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** `python -m pytest -q` (22 testes); `curl -I http://IP:8000/health` mostra `X-Greentek-Versao: 0.6.1`.
**Commit:** 2461e0d

## [0.6.0] — 2026-11-07
**O que:** botão "Ignorar" por stream, com motivo opcional. Stream ignorado continua sendo lido, mas não conta como problema, não alerta/notifica e não é reiniciado automaticamente; aparece com selo "Ignorado", motivo e contador "N ignorado(s)". "Voltar a monitorar" desfaz (alerta volta na hora se o problema persistir). Ações registradas em Eventos. Banco migrado automaticamente (colunas `ignored`, `ignore_note`, `ignored_at`). **Correção de segurança dos testes:** `tests/conftest.py` isola os testes em banco temporário; antes eles usavam `./data/central.db` (o banco real quando rodados no CT) e alguns testes novos apagam servidores.
**Por quê:** pedido do Maicon: streams com problema persistente, a resolver depois, não devem avisar à toa nem aparecer como erro.
**Arquivos:** `app/db.py`, `app/monitor.py`, `app/main.py`, `static/index.html`, `tests/test_monitor.py`, `tests/conftest.py`, `DOCUMENTACAO.md`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** `python -m pytest -q` (21 passam); Visão geral → Ignorar num stream em erro: o contador de problemas cai, aparece "1 ignorado(s)" e o reinício automático para.
**Commit:** efe2cc9.

## [0.5.0] — 2026-11-07
**O que:** Visão geral reformulada para muitos servidores: cada servidor vem recolhido, com o contador "N com problema" ao lado do estado Online; resumo no topo (online, offline, aguardando, streams com problema); botões "Expandir os com problema" e "Recolher todos"; servidores com problema aparecem primeiro, depois os offline; estado dos cartões lembrado ao atualizar. Só os cartões abertos são desenhados (tela leve com 75+ servidores).
**Por quê:** pedido do Maicon: com mais de 75 servidores a tela ficava difícil de visualizar.
**Arquivos:** `static/index.html`, `DOCUMENTACAO.md`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** abrir a Visão geral com vários servidores e conferir em 360, 768 e 1280 px; `curl -I http://IP:8000/health` mostra `X-Greentek-Versao: 0.5.0`.
**Commit:** 9baccc2

## [0.4.0] — 2026-11-07
**O que:** (1) importação em lote de servidores por planilha CSV, com verificação prévia por linha, modelo para baixar, usuário/senha padrão e proteção contra duplicados; (2) removido o campo "Hotel" do formulário, porque o nome já é o hotel (tags `hotel` antigas ficam ocultas).
**Por quê:** pedido do Maicon: cadastrar mais de 75 hotéis sem digitar um a um.
**Arquivos:** `app/importer.py`, `app/main.py`, `static/index.html`, `tests/test_monitor.py`, `DOCUMENTACAO.md`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** `python -m pytest -q` (18 passam); Servidores → Baixar modelo → preencher → Verificar arquivo → Importar.
**Commit:** 0e86ff7

## [0.3.0] — 2026-11-07
**O que:** (1) botão Editar em servidores e em canais de notificação (antes só incluir/remover); canais ganham ativar/desativar e edição parcial da configuração sem expor o token. (2) o título do stream (campo `title` do servidor) passa a aparecer em Eventos, Evidências, Visão geral, no diálogo de reinício e nas mensagens de notificação. Banco migrado automaticamente (colunas novas).
**Por quê:** pedido do Maicon: identificar o stream pelo nome e corrigir cadastros sem apagar e recriar.
**Arquivos:** `app/main.py`, `app/db.py`, `app/monitor.py`, `app/notify.py`, `app/adapters/base.py`, `static/index.html`, `tools/fake_flussonic.py`, `tests/test_monitor.py`, `DOCUMENTACAO.md`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** `python -m pytest -q` (16 passam); na tela, Servidores → Editar; Configurações → Editar canal; aba Eventos mostra o título abaixo do ID.
**Commit:** 18fd994

## [0.2.5] — 2026-11-07
**O que:** quando o Telegram recusa a mensagem, o teste do canal mostra o motivo informado por ele (ex.: "bot is not a member of the channel chat") em vez de só "HTTPStatusError". O token nunca aparece na mensagem. Assunto do e-mail trocado de "[Flussonic]" para "[Greentek]".
**Por quê:** configurar o bot `greentek_bot` para o canal `@greentek_notifica` e facilitar achar o erro; marca do painel só Greentek.
**Arquivos:** `app/notify.py`, `tests/test_monitor.py`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** `python -m pytest -q` (11 passam); na aba Configurações, "Testar" no canal.
**Commit:** 4eaa35c

## [0.2.4] — 2026-11-07
**O que:** corrigido `app/version.py`, que ficou vazio na 0.2.3 e impedia a central de iniciar.
**Por quê:** erro meu ao subir a versão (o arquivo foi aberto para escrita antes de ser lido) e o envio seguiu mesmo com um teste falhando.
**Arquivos:** `app/version.py`, `CHANGELOG.md`.
**Como testar:** `python -m pytest -q` (10 passam); `curl -I http://IP:8000/health` mostra `X-Greentek-Versao: 0.2.4`.
**Commit:** 69ac0a4

## [0.2.3] — 2026-11-07
**O que:** `DOCUMENTACAO.md` reorganizada em capítulos numerados (00 a 90); esquema registrado no `REGRAS.md` (seção 2.5). Acrescentados instalação no CT, atualização, simulação de stream em erro e referência de parâmetros.
**Por quê:** esquema de capítulos aprovado pelo Maicon.
**Arquivos:** `DOCUMENTACAO.md`, `REGRAS.md`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** abrir `DOCUMENTACAO.md` e conferir os capítulos; `curl -I http://IP:8000/health` mostra `X-Greentek-Versao: 0.2.3`.
**Commit:** 5b1cb71 (versão quebrada, corrigida na 0.2.4)

## [0.2.2] — 2026-11-07
**O que:** regra 5 do `REGRAS.md` reescrita: a marca do painel é só Greentek; nomes de terceiros podem aparecer como referência, nunca como marca do painel.
**Por quê:** pedido do Maicon.
**Arquivos:** `REGRAS.md`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** ler a regra 5; `curl -I http://IP:8000/health` mostra `X-Greentek-Versao: 0.2.2`.
**Commit:** 3f7d2e9

## [0.2.1] — 2026-11-07
**O que:** o nome "Flussonic" volta a aparecer na interface apenas como referência ao produto monitorado (formulário de servidor, texto das evidências, estado vazio). A marca do painel continua só Greentek.
**Por quê:** esclarecimento do Maicon sobre a regra 5: marca de terceiros pode aparecer, mas não como se fosse do painel.
**Arquivos:** `static/index.html`, `app/version.py`, `CHANGELOG.md`.
**Como testar:** abrir Servidores e Evidências e conferir os textos; `curl -I http://IP:8000/health` mostra `X-Greentek-Versao: 0.2.1`.
**Commit:** 22969e5

## [0.2.0] — 2026-11-07
**O que:** interface refeita seguindo o `DESIGN.md`: tema escuro com tokens Greentek, layout mobile-first (tabelas viram cartões no celular), alvos de toque de 44 px, foco visível, estados de carregando/vazio/erro, diálogos de confirmação com o nome do servidor/stream, status com texto e ícone (nunca só cor), valores técnicos em fonte monoespaçada. Nome de terceiros removido da interface.
**Por quê:** regras 4 e 5 do `REGRAS.md` e Parte 3 (web mobile-first).
**Arquivos:** `static/index.html`, `DOCUMENTACAO.md`, `CHANGELOG.md`, `app/version.py`.
**Como testar:** abrir a central em 360, 768 e 1280 px; conferir ausência de rolagem horizontal; `curl -I http://IP:8000/` mostra `X-Greentek-Versao: 0.2.0`.
**Commit:** f9653c4

## [0.1.0] — 2026-11-07
**O que:** versão beta inicial da central: cadastro de servidores (credenciais criptografadas), visão geral com filtros, monitoramento periódico com concorrência e timeout, detecção de stream com problema (status de erro, bitrate zero/ausente ou atraso acima do limite, por N verificações seguidas), alertas e canais (webhook, Telegram, e-mail), reinício automático com intervalo mínimo e limite por janela, reinício manual, evidência (JSON bruto) antes de cada reinício, histórico de eventos. Reinício confirmado no Streamer 21.10 (`GET /flussonic/api/stream_restart/{nome}`) com endereços alternativos para outras versões. Tokens e senhas mascarados nas evidências. Tentativas de reinício que falham contam no limite. Versão visível no rodapé, em `/health` e no cabeçalho `X-Greentek-Versao`.
**Por quê:** monitorar e reiniciar streams travados dos servidores dos hotéis.
**Arquivos:** `app/`, `static/index.html`, `tools/`, `tests/`, `docs/DISCOVERY.md`, `REGRAS.md`, `DESIGN.md`.
**Como testar:** `python -m pytest -q` (10 testes); `curl -I http://IP:8000/health` mostra `X-Greentek-Versao: 0.1.0`.
**Commit:** 6de38d6
