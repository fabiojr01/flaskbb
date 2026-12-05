# Modelagem Arquitetural (UML)

## 1. Diagrama de Contexto
Representa a interação do FlaskBB com os usuários e os serviços externos de persistência, cache e envio de e-mails.

```mermaid
flowchart LR
    Usuario(["Usuário (Navegador)"]) <-->|"HTTP / HTML"| FlaskBB["Sistema FlaskBB"]
    FlaskBB <-->|"SQL / ORM"| DB[("Banco de Dados\n(SQLite / PostgreSQL)")]
    FlaskBB <-->|"Leitura / Escrita"| Cache[("Cache / Sessão\n(SimpleCache / Redis)")]
    FlaskBB -->|"SMTP"| Email["Servidor de E-mail"]
```

## 2. Diagrama de Classes
Mapeia as principais entidades de domínio do banco de dados modeladas com SQLAlchemy.

```mermaid
classDiagram
    class Category {
        +int id
        +string title
        +int position
    }
    class Forum {
        +int id
        +string title
        +string description
        +int topic_count
        +int post_count
    }
    class Topic {
        +int id
        +string title
        +int views
        +bool locked
        +datetime date_created
    }
    class Post {
        +int id
        +text content
        +datetime date_created
        +datetime date_modified
    }
    class User {
        +int id
        +string username
        +string email
        +string password
        +datetime date_joined
    }
    class Group {
        +int id
        +string name
        +bool admin
        +bool mod
    }

    Category "1" --> "*" Forum : contém
    Forum "1" --> "*" Topic : agrupa
    Topic "1" --> "1..*" Post : possui
    User "1" --> "*" Topic : cria
    User "1" --> "*" Post : escreve
    Group "1" --> "*" User : classifica
```

## 3. Diagrama de Pacotes
Ilustra a organização modular do projeto dividida nos Blueprints do Flask.

```mermaid
flowchart TB
    subgraph FlaskBB["Pacote Principal (flaskbb/)"]
        Auth["flaskbb.auth\n(Autenticação e Registro)"]
        Forum["flaskbb.forum\n(Categorias, Tópicos e Posts)"]
        User["flaskbb.user\n(Perfis e Configurações)"]
        Management["flaskbb.management\n(Painel Admin e Moderação)"]
        Utils["flaskbb.utils\n(Helpers, Filtros e Permissões)"]
    end

    Auth --> Utils
    Forum --> Utils
    User --> Utils
    Management --> Forum
    Management --> User
```

## 4. Diagrama de Atividades
Detalha o fluxo de criação e validação de uma nova postagem em um tópico.

```mermaid
flowchart TD
    Inicio((Início)) --> VerificaLogin{"Usuário está\nautenticado?"}
    VerificaLogin -- "Não" --> RedirecionaLogin["Redireciona para /auth/login"]
    RedirecionaLogin --> Fim((Fim))
    VerificaLogin -- "Sim" --> PreencheForm["Preenche conteúdo em Markdown/BBCode"]
    PreencheForm --> ValidaForm{"Formulário\né válido?"}
    ValidaForm -- "Não" --> ExibeErro["Exibe mensagem de erro de validação"]
    ExibeErro --> PreencheForm
    ValidaForm -- "Sim" --> SalvaPost["Persiste Post no banco via SQLAlchemy"]
    SalvaPost --> AtualizaContadores["Atualiza contadores do Tópico e Fórum"]
    AtualizaContadores --> RenderizaTopico["Exibe tópico atualizado com tempo de leitura"]
    RenderizaTopico --> Fim
```

## 5. Diagrama de Sequência
Modela o fluxo síncrono da autenticação de um usuário na plataforma.

```mermaid
sequenceDiagram
    actor Usuario as Navegador
    participant View as flaskbb/auth/views.py
    participant Model as flaskbb/user/models.py
    participant DB as Banco SQLite

    Usuario->>View: POST /auth/login (usuário, senha)
    View->>Model: User.authenticate(login, password)
    Model->>DB: SELECT * FROM users WHERE username = ?
    DB-->>Model: Dados do usuário + hash da senha
    Model->>Model: check_password_hash(hash, password)
    alt Credenciais válidas
        Model-->>View: Retorna objeto User
        View->>View: login_user(user) cria sessão
        View-->>Usuario: HTTP 302 Redirect (/forum)
    else Credenciais inválidas
        Model-->>View: Retorna None
        View-->>Usuario: HTTP 200 (Exibe alerta de erro)
    end
```

## 6. Correspondência: Elementos UML vs. Código-Fonte

| Elemento no Diagrama (UML) | Entidade/Arquivo Mapeado no Código (FlaskBB) |
| :--- | :--- |
| Classe `User` (Diagrama de Classes) | Declarada em `flaskbb/user/models.py` |
| Classe `Topic` e `Post` (Diagrama de Classes) | Declaradas em `flaskbb/forum/models.py` |
| Pacote `flaskbb.management` (Diagrama de Pacotes) | Diretório e Blueprint em `flaskbb/management/` |
| Pacote `flaskbb.auth` (Diagrama de Pacotes) | Diretório e Blueprint em `flaskbb/auth/` |
| View `login()` (Diagrama de Sequência) | Rota e controlador definidos em `flaskbb/auth/views.py` |
| Helper de leitura (Diagrama de Atividades) | Função `estimate_reading_time` em `flaskbb/utils/helpers.py` |
