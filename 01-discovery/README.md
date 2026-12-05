# Discovery e Contexto do Software

## Visão Geral do FlaskBB
- **Problema que resolve:** Soluções de fórum tradicionais (como o antigo phpBB) eram monolíticas e legadas. O FlaskBB resolve o problema de comunicação e suporte em comunidades online oferecendo uma plataforma moderna, leve e modular baseada no ecossistema Python.
- **Público-alvo:** Comunidades online, grupos de desenvolvedores e empresas que necessitam de base de conhecimento ou plataforma de suporte técnico.
- **Principais Usuários:** Administradores de sistema, moderadores de conteúdo e membros (participantes) da comunidade.
- **Principais Funcionalidades:** Organização hierárquica (Categorias > Fóruns > Tópicos > Posts), editor de texto com suporte nativo a Markdown e BBCode, mensagens privadas, murais de perfil e painel de administração com Controle de Acesso Baseado em Papéis (RBAC).
- **Tecnologias Utilizadas:** Python, microframework Flask, SQLAlchemy (ORM), Alembic (migrações), Celery (tarefas assíncronas) e Jinja2 (templates).
- **Licença:** BSD 3-Clause (permissiva).
- **Versão/Release Analisada:** v3.0.0 (branch master atual do repositório).

## Personas e Jobs To Be Done (JTBD)
### Persona 1: Moderador da Comunidade
- **Descrição:** Usuário com permissões elevadas responsável por manter a ordem no fórum, organizar discussões nas categorias corretas e evitar a proliferação de spam.
- **Job To Be Done (JTBD):** "Quando surgirem discussões inadequadas ou spam, quero aplicar advertências e mover tópicos rapidamente para manter a comunidade organizada e saudável."

### Persona 2: Membro Participante
- **Descrição:** Desenvolvedor ou usuário final que acessa o fórum para buscar suporte, tirar dúvidas ou compartilhar conhecimento com outras pessoas.
- **Job To Be Done (JTBD):** "Quando tiver uma dúvida técnica, quero criar um tópico formatado em Markdown para obter respostas categorizadas dos demais membros da comunidade."
