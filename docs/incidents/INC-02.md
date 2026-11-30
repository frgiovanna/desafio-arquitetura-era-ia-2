# INC-02 — situação de outro colaborador ou desatualizada

## Reprodução e evidência

Ana consulta o próprio saldo; o `hr-fake` muda o saldo dela para 4 dias; Ana consulta novamente e Carlos pergunta o saldo dele. A baseline mostra a resposta de Ana reaproveitada como resposta de Carlos (18 dias), e continua servindo o valor anterior após a alteração no RH.

## Causa

As respostas pessoais passavam pelos caches exato e semântico como qualquer resposta. A leitura do sistema de RH só ocorria depois da consulta aos caches, então uma entrada antiga podia substituir a fonte de verdade.

## Correção e prova

O fluxo identifica perguntas pessoais antes do cache e não lê nem grava respostas pessoais nos dois caches. A identidade autenticada determina a consulta ao `hr-fake` em cada requisição. `INC-02-personal-cache` verifica isolamento entre Ana e Carlos e atualização de saldo.

## Decisão

[ADR-0001](../adr/0001-cache-escopado.md).
