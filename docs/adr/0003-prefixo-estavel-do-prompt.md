# ADR-0003 — manter o prefixo do prompt estável

- **Status:** aceito
- **Nível:** integração com o provider

## Contexto

O provider cobra tokens de entrada e pode cobrar menos quando reconhece um prefixo recente. A data/hora no começo do system prompt fazia o prefixo mudar em toda chamada.

## Decisão

O manual estável vem primeiro no system prompt; a data/hora local atual fica ao final da mensagem. Nenhuma chamada é removida por esse arranjo.

## Consequências e prova

O manual longo pode ser reutilizado pelo cache de prompt, mantendo a data atual para respostas dependentes do dia. `INC-04-provider-prefix-cache` exige tokens lidos do cache nas chamadas subsequentes.
