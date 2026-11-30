# INC-04 — custo sobe sem erros

## Reprodução e evidência

O item `INC-04-provider-prefix-cache` zera o registro do provider, faz duas perguntas novas que chegam ao modelo e soma `cached_tokens` nas chamadas de resposta. Na baseline o total é zero apesar de chamadas bem-sucedidas.

## Causa

O changelog de 12/08 colocou a data e a hora no início do system prompt. Como o cache do provider compara prefixos, o primeiro caractere variava a cada chamada e impedia o reaproveitamento do manual longo.

## Correção e prova

A hora atual permanece em toda chamada, mas foi movida para depois do manual estável. O provider continua recebendo a data atual e passa a encontrar um prefixo comum maior que 1.024 tokens. O item confirma o efeito observando o registro real do provider.

## Decisão

[ADR-0003](../adr/0003-prefixo-estavel-do-prompt.md).
