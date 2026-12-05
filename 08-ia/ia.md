# Registro de Uso de Inteligência Artificial (`ia.md`)

## Ferramentas Utilizadas
- **Google Gemini** (apoio técnico, levantamento de requisitos, modelagem UML e estruturação da documentação).
- **NotebookLM** (organização das fontes do edital e histórico de investigação do projeto).

## Objetivo do Uso
- **Parte Técnica e Ambiente (Fábio):** Compreender a arquitetura interna do FlaskBB, configurar o ambiente local no Windows/VS Code sem dependência de servidor Redis, gerenciar o fluxo de versionamento no GitHub (fork, branches e Pull Request) e estruturar casos de teste unitário com `pytest`.
- **Parte Documental e Arquitetural (Ryan):** Compreender o domínio e as tecnologias do FlaskBB (Markdown/BBCode, Blueprints), extrair Requisitos Funcionais e Não Funcionais com evidências no código, elaborar histórias de usuário com cenários BDD, gerar os 5 diagramas UML em sintaxe Mermaid e estruturar a análise ética.

## Principais Prompts Utilizados

### 1. Compreensão de arquitetura e configuração local (Windows / SQLite / Jinja2)
> "Como configurar o FlaskBB localmente no Windows 11 usando SQLite sem depender do Redis, e onde o projeto registra filtros customizados para os templates Jinja2?"

### 2. Resolução de erros de ambiente, Git e autenticação
> "Ao rodar git status, o arquivo flaskbb.cfg não aparece mesmo salvo, e ao dar git push recebi Password authentication is not supported. Como resolver isso no VS Code?"

### 3. Elaboração de cenários de teste unitário
> "Quais cenários de borda devo cobrir em testes unitários com pytest para uma função que calcula tempo de leitura (200 palavras/min) ignorando sintaxe Markdown?"

### 4. Isolamento da execução do pytest
> "Ao executar pytest apenas no meu arquivo de teste unitário no FlaskBB, ocorreu ModuleNotFoundError: No module named 'responses' no conftest.py e depois unrecognized arguments: --numprocesses --dist. Como rodar apenas o teste unitário isolado?"

### 5. Fluxo de Pull Request e Code Review em fork
> "Ao abrir o Pull Request da branch feature/tempo-leitura, o GitHub apontou por padrão para o repositório oficial flaskbb/flaskbb. Como redirecionar para o nosso fork e estruturar a descrição do PR?"

### 6. Levantamento de Requisitos, BDD e Modelagem UML (Mermaid)
> "Com base na estrutura de pastas e arquivos reais do FlaskBB, ajude a mapear 4 Requisitos Funcionais e 4 Não Funcionais com evidências no código, cenários BDD e os 5 diagramas UML (Contexto, Classes, Pacotes, Atividades e Sequência) em sintaxe Mermaid."

## Resultados Utilizados
- Explicações sobre a arquitetura modular baseada em *Blueprints* e sobre o registro de filtros Jinja2 em `configure_template_filters` (`flaskbb/app.py`).
- Orientações de *troubleshooting* no Windows/VS Code (uso de `git add -f` para arquivo ignorado no `.gitignore`, contorno do Redis via `SimpleCache` e ajuste do destino do Pull Request para o fork da dupla).
- Sugestão de casos de borda para os testes unitários (texto vazio/`None`, fronteira exata de 200/201 palavras e remoção de blocos Markdown) e uso das flags `--noconftest -o addopts=""` no `pytest`.
- Estruturação dos diagramas UML em código Mermaid e organização padronizada das Histórias de Usuário e cenários BDD.

## Resultados Descartados
- Sugestões de implementar a *Issue #544* simultaneamente ao MVP, descartadas por gestão de escopo e prazo (mantida apenas como meta estendida).
- Comando sugerido `flaskbb change-password` durante testes de login, descartado após verificação no terminal de que a CLI do FlaskBB utiliza outro comando e de que a credencial original já estava acessível.
- Texto padrão em inglês do template de Pull Request do repositório original do FlaskBB, substituído por descrição própria em português alinhada ao trabalho.
- Instruções de configuração apontando para servidor Redis ativo (`redis://localhost:6379`), substituídas por cache em memória local (`SimpleCache`).

## Como as Informações Foram Verificadas
Nenhuma resposta da IA foi utilizada como evidência direta sem validação prática:
- **Inspeção direta do código-fonte:** Confirmação no repositório das rotas, modelos, funções e imports existentes (`flaskbb/app.py`, `flaskbb/utils/helpers.py`, `flaskbb/templates/forum/topic.html`, `flaskbb/auth/views.py`, `flaskbb/forum/models.py` e `flaskbb/user/models.py`).
- **Execução prática no navegador:** Inicialização do servidor em `http://127.0.0.1:5000` com criação e edição de tópicos curtos e longos para confirmar a atualização dinâmica de `1 min de leitura` para `3 min de leitura`.
- **Execução automatizada de testes:** Validação no terminal com `pytest`, confirmando a passagem dos 5 cenários (`5 passed in 2.04s`).
- **Verificação no GitHub:** Conferência do diff de 4 arquivos, abertura, revisão formal (*Code Review*) e merge do Pull Request `#1` no fork da dupla (`fabiojr01/flaskbb`), além da conferência da renderização visual dos diagramas Mermaid no navegador.
