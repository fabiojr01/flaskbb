# Planejamento da Evolução e MVP

## 1. Proposta de Evolução
- **Problema identificado:** Ao abrir ou navegar por discussões extensas no fórum, o leitor não possui uma estimativa prévia do tamanho do texto nem de quanto tempo levará para ler a postagem principal antes de engajar na leitura.
- **Usuário afetado:** Membros participantes e visitantes da comunidade que acessam o fórum em busca de respostas rápidas ou tutoriais técnicos.
- **Evidência:** Análise direta da interface de visualização de tópicos (`flaskbb/templates/forum/topic.html`) e do modelo de postagens (`flaskbb/forum/models.py`), onde são exibidos apenas o título, autor, data e contagem de respostas, sem metadados de extensão ou tempo de leitura.
- **Solução proposta:** Implementar um indicador dinâmico de **tempo estimado de leitura** (ex.: `⏱️ X min de leitura`) no cabeçalho dos tópicos, calculado automaticamente com base na quantidade de palavras da postagem principal (média de 200 palavras por minuto, arredondado para cima) e desconsiderando marcações de sintaxe Markdown e blocos de código.
- **Benefício esperado:** Melhorar a experiência de uso (UX) e a previsibilidade da leitura, permitindo que o usuário avalie rapidamente o esforço de leitura de cada discussão.
- **Prioridade:** Alta para a entrega experimental (baixo risco técnico, zero impacto no banco de dados e alto valor visual).

## 2. Definição do Produto Mínimo Viável (MVP)
- **O que será desenvolvido:**
  - Função utilitária em Python para limpeza de sintaxe Markdown/blocos de código e cálculo do tempo de leitura (mínimo de 1 minuto).
  - Registro da função como filtro customizado do motor de templates Jinja2.
  - Exibição de um selo visual dinâmico ao lado do título do tópico contendo o tempo calculado a partir da postagem inicial (`topic.first_post.content`).
  - Suíte de testes unitários automatizados cobrindo casos de borda (texto vazio, curto, fronteira exata de 200/201 palavras, texto longo e formatação Markdown).
- **Valor entregue:** Feedback visual imediato e preciso ao leitor diretamente na tela do tópico, sem degradar a performance de carregamento.
- **O que ficará fora do MVP:**
  - Soma do tempo de leitura de todas as respostas subsequentes do tópico (paginação).
  - Configuração dinâmica da velocidade de leitura (palavras por minuto) pelo painel administrativo.
  - Implementação da *Issue #544* (alerta para moderadores em primeiras postagens de novos usuários), mantida apenas como meta estendida condicional ao tempo.
- **Justificativa das escolhas:** O escopo foi delimitado para garantir uma intervenção pontual, segura e testável dentro do prazo da disciplina, evitando alterações de esquema no banco de dados (migrações Alembic) e isolando a regra de negócio em uma função pura de fácil cobertura por testes automatizados.

## 3. Análise de Impacto
- **Pacotes e Módulos:**
  - `flaskbb/utils/helpers.py`: adição da função pura `estimate_reading_time(text, words_per_minute=200)`.
  - `flaskbb/app.py`: registro do filtro Jinja2 `reading_time` dentro de `configure_template_filters`.
- **Interfaces (Templates):**
  - `flaskbb/templates/forum/topic.html`: inserção do selo visual ao lado do cabeçalho do título do tópico aplicando o filtro `reading_time`.
- **Testes:**
  - `tests/unit/test_reading_time.py`: criação de 5 testes unitários automatizados via `pytest` validando o comportamento da função.
- **Banco de Dados e APIs:** Nenhum impacto (não requer novas colunas, tabelas ou alterações em endpoints REST).
