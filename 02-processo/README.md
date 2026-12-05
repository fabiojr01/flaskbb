# Evolução e Processo de Software

## 3 Marcos Históricos de Evolução
A partir da análise do histórico de versões registrado no arquivo oficial [`CHANGES`](https://github.com/flaskbb/flaskbb/blob/master/CHANGES) e nas [Tags/Releases](https://github.com/flaskbb/flaskbb/tags) do repositório oficial do FlaskBB, destacam-se três marcos concretos da evolução arquitetural do projeto:

1. **Adoção do Sistema de Plugins via `pluggy` (Versão `2.0`):**
   - **Evidência:** Registro da versão `2.0` no histórico oficial [`CHANGES`](https://github.com/flaskbb/flaskbb/blob/master/CHANGES) e na aba de [Tags do repositório](https://github.com/flaskbb/flaskbb/tags).
   - **Impacto:** Reestruturação completa do núcleo do sistema com a introdução da arquitetura de *hooks* usando a biblioteca `pluggy` e CLI baseada em `Click`, permitindo acoplar extensões e temas sem alterar o código principal (*core*).

2. **Atualização de Dependências e Suporte Moderno a Python/SQLAlchemy (Versão `2.1.0`):**
   - **Evidência:** Registro da versão `2.1.0` no arquivo [`CHANGES`](https://github.com/flaskbb/flaskbb/blob/master/CHANGES) e nas [Releases oficiais](https://github.com/flaskbb/flaskbb/releases).
   - **Impacto:** Remoção de suporte a versões legadas do Python e atualização da camada de persistência e tarefas assíncronas (SQLAlchemy, Flask e Celery), preparando a base para padrões modernos de consultas ORM.

3. **Modernização da Arquitetura e Transição para a Série 3 (Versão `3.0.0`):**
   - **Evidência:** Arquivo [`pyproject.toml`](https://github.com/flaskbb/flaskbb/blob/master/pyproject.toml) (`version = "3.0.0"`) na raiz do repositório analisado e histórico de evolução entre `2.2.1` e `3.0.0` em [`CHANGES`](https://github.com/flaskbb/flaskbb/blob/master/CHANGES).
   - **Impacto:** Consolidação das atualizações modernas do ecossistema Flask/SQLAlchemy e padronização da estrutura modular de *Blueprints* utilizada como base para este trabalho.

## Processo de Desenvolvimento e Práticas
O FlaskBB não adota um modelo engessado tradicional (como o Cascata), mas incorpora fortemente práticas de **Desenvolvimento Ágil** e **Engenharia de Software Moderna** alinhadas à realidade colaborativa do modelo *Open Source*. Foram observadas e analisadas criticamente três práticas fundamentais no repositório:

1. **Integração Contínua (CI):** O projeto emprega fluxos automatizados (*workflows*) através do GitHub Actions (pasta [`.github`](https://github.com/flaskbb/flaskbb/tree/master/.github)). Toda vez que um novo *commit* ou *Pull Request* é enviado, baterias de testes automatizados (via `pytest`) e validadores de qualidade de código (`flake8` e `mypy`) são executados automaticamente, garantindo estabilidade e evitando regressões.
2. **Desenvolvimento Incremental:** O ciclo de vida do fórum é guiado por entregas fracionadas e seguras usando Versionamento Semântico (*SemVer*). As melhorias e correções são planejadas em *milestones* e entregues de maneira incremental (como observado na progressão `2.0` -> `2.1.0` -> `2.2.1` -> `3.0.0`), entregando valor contínuo sem quebrar instâncias em produção.
3. **Revisão por Pares (*Code Review*) via Pull Requests:** A governança do projeto utiliza uma abordagem *Trunk-based* moderada: nenhum código entra diretamente na ramificação principal. Toda alteração exige a abertura de um *Pull Request* (PR), que passa obrigatoriamente por revisão técnica dos mantenedores e aprovação dos testes automatizados antes do *merge*.
