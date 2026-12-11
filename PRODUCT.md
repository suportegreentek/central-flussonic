# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users
Equipe de suporte/NOC da Greentek. Vigia vários hotéis ao mesmo tempo, muitas vezes em tela grande ou TV, e precisa achar o problema rápido.

## Product Purpose
Central Flussonic: painel web que monitora vários servidores Flussonic (um por hotel) pela API HTTP, detecta streams travados, salva evidência (JSON bruto) e reinicia automaticamente com limites. Sucesso = problema visto e resolvido antes do hóspede notar.

## Positioning
Visão única de todos os hotéis com detecção, evidência e reinício controlado, em vez de abrir cada servidor Flussonic separadamente.

## Operating Context
Telas: Servidores, Evidências, Configurações, CDNs, Canais (miniaturas, usada exposta em TV/monitor), Gráficos. Horários gravados em UTC, exibidos em America/Sao_Paulo. Marca do painel: só "Greentek" / "Greentek Soluções Inteligentes"; nomes de terceiros (Flussonic) só como referência ao produto monitorado.

## Capabilities and Constraints
- Leitura é o padrão; escrita (reinício) só com cuidado e limites. Reinício automático desligado por padrão.
- Idioma: português do Brasil.
- Visual segue DESIGN.md (regra do projeto: "DESIGN.md é lei").

## Brand Commitments
Marca Greentek; base visual em DESIGN.md.

## Product Principles
1. Estado dos hotéis de relance, sem abrir nada.
2. Segurança das ações: leitura por padrão, escrita com confirmação e limites.
3. A tela de monitoramento (TV) deve funcionar de longe.
4. Estado sempre visível: carregando, vazio, erro, sucesso.
