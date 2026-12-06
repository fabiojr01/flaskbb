# Requisitos e Histórias de Usuário

Este documento detalha os requisitos funcionais e não funcionais extraídos a partir da engenharia reversa do código-fonte do FlaskBB, além da modelagem de Histórias de Usuário e cenários de teste (BDD). A evolução prática proposta pela dupla (Indicador de Tempo de Leitura) foi integrada como o quarto requisito funcional.

## 1. Requisitos Funcionais (RF) com Evidências

* **RF01 – Autenticação e Gestão de Sessão:** O sistema deve permitir que usuários realizem login com credenciais válidas e gerenciem sua sessão.
  * *Evidência no código:* Implementado nas rotas de `flaskbb/auth/views.py` e nos formulários WTForms em `flaskbb/auth/forms.py`.
* **RF02 – Criação e Gestão de Tópicos:** Usuários autenticados devem conseguir criar novos tópicos e responder a postagens de terceiros dentro dos fóruns.
  * *Evidência no código:* Implementado nas rotas de `flaskbb/forum/views.py` e modelado nas classes `Topic` e `Post` em `flaskbb/forum/models.py`.
* **RF03 – Controle de Acesso Baseado em Papéis (RBAC):** Apenas usuários pertencentes a grupos com privilégios elevados (moderadores/administradores) podem acessar painéis de gestão e moderação.
  * *Evidência no código:* Controle restrito utilizando decorators de permissão na camada de controle em `flaskbb/management/views.py`.
* **RF04 – Cálculo de Tempo de Leitura (MVP de Evolução):** O sistema deve calcular automaticamente o tempo estimado de leitura da postagem principal de um tópico, ignorando marcações Markdown, e exibi-lo no cabeçalho.
  * *Evidência no código:* Lógica de cálculo adicionada em `flaskbb/utils/helpers.py`, registrada como filtro Jinja2 em `flaskbb/app.py` e exibida no template `flaskbb/templates/forum/topic.html` (Pull Request #1).

## 2. Requisitos Não Funcionais (RNF) com Evidências

* **RNF01 – Segurança de Senhas (Hashing):** O sistema não deve armazenar senhas em texto puro, aplicando algoritmos de criptografia seguros para proteção de dados.
  * *Evidência no código:* Utilização do Werkzeug security para hashing no modelo de usuário em `flaskbb/user/models.py`.
* **RNF02 – Persistência Agnóstica (ORM):** A arquitetura deve ser compatível com múltiplos bancos de dados (SQLite, PostgreSQL, MySQL) sem necessidade de reescrever queries SQL.
  * *Evidência no código:* Abstração configurada através do SQLAlchemy em `flaskbb/configs/default.py` (variável `SQLALCHEMY_DATABASE_URI`).
* **RNF03 – Extensibilidade Arquitetural:** O fórum deve suportar a adição de novas funcionalidades através de plugins independentes, sem alteração no código-fonte principal (*core*).
  * *Evidência no código:* Implementação baseada em *hooks* utilizando a biblioteca `pluggy` gerenciada em `flaskbb/plugins/manager.py`.
* **RNF04 – Internacionalização (i18n):** A interface da aplicação deve suportar renderização em múltiplos idiomas.
  * *Evidência no código:* Configuração de idiomas via extensão `Flask-BabelPlus` e utilização de dicionários localizados no diretório `flaskbb/translations/`.

---

## 3. Histórias de Usuário e Cenários de Teste (BDD)

Abaixo estão 4 Histórias de Usuário (representando os RFs mapeados) com seus respectivos cenários de teste seguindo o padrão Gherkin.

### História 1: Autenticação de Usuário (Refere-se ao RF01)
**Como** membro registrado da comunidade, 
**Quero** fazer login com meu nome de usuário e senha, 
**Para** acessar minha conta e participar ativamente das discussões do fórum.

* **Cenário 1.1: Login bem-sucedido**
  * **Dado** que o usuário está na página de login (`/auth/login`)
  * **Quando** ele preenche o usuário "marina" e a senha "senha_segura" corretamente
  * **Então** o sistema autentica a sessão e redireciona o usuário para a página inicial do fórum.
* **Cenário 1.2: Tentativa de login com senha incorreta**
  * **Dado** que o usuário está na página de login
  * **Quando** ele preenche uma senha que não corresponde à cadastrada
  * **Então** o sistema exibe uma mensagem de erro informando "credenciais inválidas" e mantém o usuário na página de login.

### História 2: Criação de Tópicos (Refere-se ao RF02)
**Como** membro da comunidade, 
**Quero** publicar um novo tópico contendo título e conteúdo, 
**Para** iniciar uma nova discussão técnica com os demais membros.

* **Cenário 2.1: Publicação de tópico válida**
  * **Dado** que o usuário está logado e acessou um fórum específico
  * **Quando** ele preenche o formulário com um título e uma mensagem válida e clica em "Enviar"
  * **Então** o sistema salva o tópico no banco de dados e exibe a página do novo tópico publicado.
* **Cenário 2.2: Falha ao publicar tópico sem título**
  * **Dado** que o usuário está no formulário de criação de tópico
  * **Quando** ele tenta submeter a postagem com o campo "Título" em branco
  * **Então** o sistema bloqueia a criação e exibe um alerta de campo obrigatório.

### História 3: Trancar Tópicos (Refere-se ao RF03)
**Como** moderador do fórum, 
**Quero** trancar tópicos finalizados ou que infrinjam as regras, 
**Para** bloquear novas postagens de membros na respectiva discussão.

* **Cenário 3.1: Moderador trancando um tópico**
  * **Dado** que um usuário com privilégios de moderador acessa um tópico ativo
  * **Quando** ele seleciona a opção "Trancar Tópico" no menu de moderação
  * **Então** o sistema atualiza o status da discussão e remove o botão de "Responder" para os membros comuns.
* **Cenário 3.2: Usuário comum tentando trancar um tópico**
  * **Dado** que um usuário padrão (sem privilégios) acessa um tópico
  * **Quando** ele inspeciona as opções disponíveis na interface
  * **Então** a ação de moderação "Trancar Tópico" não deve ser exibida nem acessível para ele.

### História 4: Estimativa de Tempo de Leitura (Refere-se ao RF04 - MVP)
**Como** leitor do fórum, 
**Quero** visualizar uma estimativa de minutos de leitura no cabeçalho dos tópicos, 
**Para** ter previsibilidade do tamanho do conteúdo antes de iniciar a leitura.

* **Cenário 4.1: Cálculo para um texto longo**
  * **Dado** que a postagem principal de um tópico possui cerca de 600 palavras puras
  * **Quando** o sistema renderizar a visualização da postagem através do filtro Jinja2
  * **Então** o sistema deve dividir por 200, arredondar para cima e exibir a etiqueta "⏱️ 3 min de leitura".
* **Cenário 4.2: Limpeza de sintaxe de marcação**
  * **Dado** que a postagem possui 100 palavras normais e longos blocos de código e links Markdown
  * **Quando** a função `estimate_reading_time` processar a string
  * **Então** o sistema deve ignorar os blocos de código no cálculo e retornar "⏱️ 1 min de leitura".
