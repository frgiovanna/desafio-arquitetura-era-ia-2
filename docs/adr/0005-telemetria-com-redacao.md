# ADR-0005 — captura de conteúdo por ambiente e redação no Collector

- **Status:** aceito
- **Nível:** observabilidade e privacidade

## Contexto

Traces sem etapas dificultam encontrar falhas, mas capturar prompt sempre expôs CPF e salário no backend. A política precisa ser controlável por ambiente e proteger também contra captura acidental futura.

## Decisão

Cada chamada gera spans de cache, retrieval e modelo. Production guarda metadados, nunca conteúdo; development pode guardar pergunta, resposta e mensagens de entrada. CPF e salário não são colocados no contexto do modelo. O Collector aplica redação de CPF e valor monetário nos atributos de conteúdo antes de encaminhar ao Jaeger.

## Consequências e prova

Development oferece detalhe de suporte com redação no ponto de exportação. O Collector precisa permanecer no caminho entre aplicação e Jaeger. `INC-06-no-personal-telemetry` confirma traces presentes e ausência dos valores de fixture em production.
