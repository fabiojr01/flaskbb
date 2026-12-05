# Evolução e Processo de Software

## 3 Marcos Históricos de Evolução
A partir da análise do histórico de *Releases* e *Commits* do repositório oficial do FlaskBB (`https://github.com/flaskbb/flaskbb/releases`), destacam-se três marcos concretos da evolução arquitetural do projeto:

1. **Adoção do Sistema de Plugins via `pluggy` (Release `v2.0`):**
   - **Evidência:** [Release v2.0](https://github.com/flaskbb/flaskbb/releases/tag/v2.0)
   - **Impacto:** Reestruturação completa do núcleo do sistema com a introdução da arquitetura de *hooks* usando a biblioteca `pluggy` e CLI baseada em `Click`, permitindo acoplar extensões e temas sem alterar o código principal (*core*).

2. **Atualização de Dependências e Suporte Moderno a Python/SQLAlchemy (Release `v2.1.0`):**
   - **Evidência:** [Release v2.1.0](https://github.com/flaskbb/flaskbb/releases/tag/v2.1.0)
   - **Impacto:** Remoção de suporte a versões legadas do Python e atualização da camada de persistência e tarefas assíncronas (SQLAlchemy, Flask e Celery), preparando a base para padrões modernos de consultas ORM.

3. **Modernização da Arquitetura e Transição para a Série 3 (Release `v3.0.0`):**
   - **Evidência:** [Release v3.0.0](https://github.com/flaskbb/flaskbb/releases/tag/v3.0.0) (versão base clonada e analisada neste trabalho)
   - **Impacto:** Consolidação das atualizações de dependências modernas do ecossistema Flask/SQLAlchemy e padronização da estrutura modular de *Blueprints* após as entregas incrementais da linha `v2.2.x`.

## Processo de Desenvolvimento e Práticas
O FlaskBB não adota um modelo engessado tradicional (como o Cascata), mas incorpora fortemente práticas de **Desenvolvimento Ágil** e **Engenharia de Software Moderna** alinhadas à realidade colaborativa do modelo *Open Source*. Foram observadas e analisadas criticamente três práticas fundamentais no repositório:

1. **Integração Contínua (CI):** O projeto emprega fluxos automatizados (*workflows*) através do GitHub Actions (diretório `.github/workflows/`). Toda vez que um novo *commit* ou *Pull Request* é enviado, baterias de testes automatizados (via `pytest`) e validadores de qualidade de código (`flake8` e `mypy`) são executados automaticamente, garantindo estabilidade e evitando regressões.
2. **Desenvolvimento Incremental:** O ciclo de vida do fórum é guiado por entregas fracionadas e seguras usando Versionamento Semântico (*SemVer*). As melhorias e correções são planejadas em *milestones* e entregues de maneira incremental (como observado na progressão das releases `v2.0` -> `v2.1.0` -> `v2.2.1` -> `v3.0.0` -> `v3.0.1`), entregando valor contínuo sem quebrar instâncias em produção.
3. **Revisão por Pares (*Code Review*) via Pull Requests:** A governança do projeto utiliza uma abordagem *Trunk-based* moderada: nenhum código entra diretamente na ramificação principal. Toda alteração exige a abertura de um *Pull Request* (PR), que passa obrigatoriamente por revisão técnica dos mantenedores e aprovação dos testes automatizados antes do *merge*.
