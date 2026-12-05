# Implementação Experimental — Indicador de Tempo Estimado de Leitura

## Dados do Versionamento
- **Repositório:** https://github.com/fabiojr01/flaskbb
- **Branch da intervenção:** `feature/tempo-leitura` (a partir da `master`)
- **Pull Request:** [#1 — feat(forum): adicionar indicador de tempo estimado de leitura nos tópicos](https://github.com/fabiojr01/flaskbb/pull/1)
- **Commit principal:** `feat(forum): adicionar indicador de tempo estimado de leitura nos topicos`
- **Revisão por pares (*Code Review*):** realizada e aprovada por `@ryanlopesd`

## Descrição da Alteração
Foi implementado o MVP da evolução proposta: um indicador dinâmico de *tempo estimado de leitura* exibido no cabeçalho da página de visualização de tópicos. O cálculo utiliza a média de 200 palavras por minuto com arredondamento para cima (`math.ceil`), desconsiderando sintaxe Markdown e blocos de código, sem exigir alterações ou migrações no banco de dados.

### Arquivos Alterados e Criados
- `flaskbb/utils/helpers.py`: adicionada a função utilitária `estimate_reading_time(text, words_per_minute=200)` para limpar marcações Markdown/código, contar palavras e retornar o tempo estimado (mínimo de 1 minuto).
- `flaskbb/app.py`: importada a função e registrada como filtro Jinja2 (`reading_time`) dentro de `configure_template_filters`.
- `flaskbb/templates/forum/topic.html`: adicionado o selo visual (`⏱️ X min de leitura`) ao lado do título do tópico, aplicando o filtro `reading_time` ao conteúdo da postagem principal (`topic.first_post.content`).
- `tests/unit/test_reading_time.py`: criados 5 testes unitários automatizados para validar a lógica de cálculo.

## Testes e Evidências

### 1. Testes Unitários Automatizados (pytest)
Foram executados 5 cenários cobrindo:
1. Texto vazio, `None` ou apenas espaços (retorna `1`).
2. Texto curto com 50 palavras (retorna `1`).
3. Fronteira exata de 200 palavras (`1`) e 201 palavras (`2`).
4. Texto longo com 600 palavras (retorna `3`).
5. Texto contendo formatação Markdown e bloco de código ignorado no cálculo (retorna `1`).

Comando executado:
```powershell
pytest --noconftest -o addopts="" tests/unit/test_reading_time.py
```
**Resultado:** `5 passed in 2.04s`.

### 2. Validação Manual no Navegador
- **Tópico curto ("Verificação"):** exibiu `1 min de leitura`.
- **Tópico longo ("Verificacao maior", com o poema *A Máquina do Mundo* de Carlos Drummond de Andrade):** exibiu `3 min de leitura`.
