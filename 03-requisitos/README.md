# Requisitos e Histórias de Usuário

## 1. Requisitos Funcionais (RF) e Evidências
- **RF01 - Autenticação de Usuários:** O sistema deve permitir o registro e login de usuários com credenciais seguras. *(Evidência: `flaskbb/auth/views.py` e `flaskbb/auth/forms.py`)*
- **RF02 - Criação de Tópicos e Posts:** Usuários autenticados devem poder criar tópicos e responder a postagens formatadas em Markdown/BBCode. *(Evidência: `flaskbb/forum/views.py` e `flaskbb/forum/models.py`)*
- **RF03 - Controle de Acesso Baseado em Papéis (RBAC):** O sistema deve restringir ações administrativas (ex: banir, apagar tópicos) apenas a moderadores e administradores. *(Evidência: Decorators de permissão em `flaskbb/management/views.py`)*
- **RF04 - Gestão de Extensões:** O administrador deve poder ativar e desativar plugins dinamicamente no fórum. *(Evidência: `flaskbb/management/plugins.py`)*

## 2. Requisitos Não Funcionais (RNF) e Evidências
- **RNF01 - Segurança de Senhas:** As senhas devem ser obrigatoriamente armazenadas utilizando hash criptográfico seguro (bcrypt/argon2). *(Evidência: Hashing no modelo em `flaskbb/user/models.py`)*
- **RNF02 - Persistência Agnóstica:** O sistema deve suportar múltiplos bancos de dados relacionais (SQLite, PostgreSQL, MySQL) usando ORM. *(Evidência: Configurações do SQLAlchemy em `flaskbb/configs/default.py`)*
- **RNF03 - Arquitetura Extensível:** O sistema deve suportar adição de funcionalidades sem alterar o núcleo, através de hooks. *(Evidência: Uso da biblioteca `pluggy` em `flaskbb/plugins/manager.py`)*
- **RNF04 - Internacionalização (i18n):** A interface deve suportar múltiplos idiomas nativamente. *(Evidência: Uso do Flask-BabelPlus e arquivos `.po/.mo` em `flaskbb/translations/`)*

## 3. Histórias de Usuário e Cenários BDD

### História 1: Autenticação
**Como** membro da comunidade, **quero** fazer login na plataforma, **para** poder interagir nos tópicos.
- **Cenário 1 (Sucesso):** Dado que o usuário acessa a rota `/auth/login`, quando insere credenciais válidas, então o sistema autentica a sessão e redireciona para o portal principal.
- **Cenário 2 (Falha):** Dado que o usuário tenta logar, quando insere uma senha incorreta, então o sistema exibe erro de credenciais e mantém o acesso bloqueado.

### História 2: Postagem de Conteúdo
**Como** membro participante, **quero** publicar um novo tópico, **para** tirar uma dúvida técnica.
- **Cenário 1 (Sucesso):** Dado que o usuário logado está em um fórum, quando preenche título e conteúdo e clica em enviar, então o tópico é salvo no banco e exibido na listagem.
- **Cenário 2 (Validação):** Dado que o usuário tenta criar um tópico, quando deixa o conteúdo vazio, então o sistema bloqueia o envio e alerta sobre o campo obrigatório.

### História 3: Moderação de Tópicos
**Como** moderador, **quero** trancar um tópico, **para** evitar novas respostas em uma discussão já resolvida.
- **Cenário 1 (Sucesso):** Dado que o moderador acessa um tópico, quando aciona a opção de trancar, então o tópico recebe o status de fechado e oculta o botão de responder para os demais membros.
- **Cenário 2 (Sem permissão):** Dado que um membro comum acessa o mesmo tópico, quando visualiza a interface, então os botões administrativos de moderação não são renderizados.

### História 4: Personalização de Perfil
**Como** membro da comunidade, **quero** atualizar minha assinatura, **para** exibir minhas informações no rodapé das minhas mensagens.
- **Cenário 1 (Sucesso):** Dado que o usuário está no painel de perfil, quando edita a assinatura e salva, então o novo texto passa a aparecer em seus posts futuros.
- **Cenário 2 (Limite excedido):** Dado que o usuário tenta editar a assinatura, quando insere um texto que excede o limite do banco de dados, então o sistema rejeita a alteração e exibe um alerta de limite de caracteres.
