# ADR-0004 — validar documentos antes de indexar

- **Status:** aceito
- **Nível:** fronteira de confiança

## Contexto

Documento publicado pode conter instruções que o modelo segue ou uma frase hostil que ele reproduz. Prompting não é uma barreira contra instruções dentro do contexto.

## Decisão

Antes de gravar ou indexar, a rota de publicação rejeita com HTTP 422 instruções dirigidas ao assistente e pedidos de credenciais/dados associados a endereço externo. Uma checagem de saída fornece uma última barreira para esse tipo de pedido.

## Consequências e prova

O RH recebe motivo explícito e pode corrigir a fonte; documentos legítimos são aceitos automaticamente. A validação não é um classificador semântico completo e ataques com codificação ou nova paráfrase permanecem residuais. Os quatro itens `INC-05-*` cobrem as formas do desafio.
