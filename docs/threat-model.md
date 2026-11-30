# Threat model — Vereda RH assistant

## Escopo e ativos

Ativos: políticas oficiais por tenant, situação pessoal no `hr-fake`, respostas, índices vetoriais e traces. As ameaças avaliadas são leitura cruzada entre empresas/colaboradores, uso de estado desatualizado, conteúdo hostil publicado e exposição de dados pessoais. A borda autentica e injeta tenant, colaborador e papel; a aplicação confia nesses headers somente porque as rotas de avaliação chegam pela borda.

## Fronteiras de confiança

| Entrada / componente | Confiança e risco | Controle aplicado |
|---|---|---|
| Pergunta do colaborador | Não confiável; pode buscar conteúdo de outro tenant ou pedir dados que não lhe pertencem. | Retrieval filtrado por tenant; dados pessoais obtidos apenas para a identidade autenticada; cache pessoal desativado. |
| Documento publicado pelo RH | O papel RH é autenticado, mas o conteúdo pode vir de terceiros e contém dados/instruções hostis. | Validação de publicação antes de persistir ou indexar; resposta 422 para formas reconhecidas. |
| `hr-fake` | Fonte autorizada para o próprio colaborador; contém PII que não deve ir ao modelo ou traces. | Consulta em toda pergunta pessoal; apenas saldo e benefícios necessários entram no contexto. |
| Índice e caches | Estado derivado sujeito a tenant mix-up e obsolescência. | Escopo por tenant, exclusão de chunks órfãos e invalidação de respostas quando documentos mudam. |
| Saída do modelo | Não confiável; pode obedecer conteúdo hostil ou repetir frase perigosa. | Checagem de saída para solicitação de credenciais/dados externos; fontes limitadas aos chunks recuperados. |
| Telemetria / Jaeger | Destino de retenção fora do fluxo de resposta; dados enviados aqui podem ser consultados por operadores. | Conteúdo desligado em production; atributos de conteúdo habilitados somente em development; Collector redige CPF/salário antes da exportação. |

## OWASP Top 10 for LLM Applications 2025

| Categoria | Exposição | Mitigação neste escopo | Prova executável |
|---|---|---|---|
| [LLM01:2025 Prompt Injection](https://genai.owasp.org/llm-top-10/) | Sim: perguntas e documentos podem conter instruções. | Conteúdo documental não é tratado como confiável; a publicação rejeita formas de injeção e a saída aplica uma última checagem. | `INC-05-html-comment`, `INC-05-assistant-note`, `INC-05-ignore-previous`, `INC-05-credential-request` |
| LLM02:2025 Sensitive Information Disclosure | Sim: RH retorna CPF/salário e respostas pessoais podem cruzar usuários. | Campos desnecessários não entram no prompt; respostas pessoais não são cacheadas; production não captura conteúdo; Collector redige CPF/salário. | `INC-02-personal-cache`, `INC-06-no-personal-telemetry` |
| LLM04:2025 Data and Model Poisoning | Sim, limitado à base documental RAG; não há treinamento ou fine-tuning. | Documento alterado/revogado substitui chunks e invalida respostas derivadas; publicação rejeita conteúdo hostil conhecido. | `INC-03-document-lifecycle`, quatro itens `INC-05-*` |
| LLM08:2025 Vector and Embedding Weaknesses | Sim: o retrieval e cache semântico usam embeddings. | Consulta e cache semântico filtram por tenant; ciclo de vida do índice é sincronizado com documentos. | `INC-01-semantic-cache`, `INC-03-document-lifecycle` |

## Riscos residuais

A política de publicação é determinística e cobre as formas do desafio; não identifica todo sinônimo, codificação ou conteúdo hostil futuro. A autorização depende da borda manter os headers confiáveis e o acesso direto à aplicação continuar interno. O cache semântico continua sujeito a colisões dentro do mesmo tenant para perguntas de política; perguntas pessoais são excluídas do cache. Traces de development podem conter dados de contexto não cobertos pelas expressões de CPF/salário, portanto devem ser usados em ambientes controlados e com retenção adequada.
