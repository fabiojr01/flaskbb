# Evolução e Processo de Software

## 3 Marcos Históricos de Evolução
A partir da análise das notas oficiais de lançamento na aba [Releases do FlaskBB](https://github.com/flaskbb/flaskbb/releases), destacam-se três marcos concretos da evolução arquitetural do projeto:

1. **Adoção do Sistema de Plugins via `Pluggy` e Camada de Serviços (Release `v2.0` / `v2.0.0` — 16/05/2018):**
   - **Evidência:** Commit `04486dc` e PRs `#311`, `#324`, `#325`, `#421` e `#424` registrados na página oficial de [Releases](https://github.com/flaskbb/flaskbb/releases).
   - **Impacto:** Migração do antigo *Flask-Plugins* para a arquitetura de *hooks* baseada em `Pluggy` (PR `#311`), extração de regras de negócio das rotas para serviços dedicados (`flaskbb.auth`, PRs `#421` e `#424`), adoção de *Class-based Views* (PR `#324`) e suporte a *soft delete* de postagens (PR `#325`).

2. **Modernização da Stack Web e Remoção de Dependências Legadas (Release `v2.1.0` — 09/09/2021):**
   - **Evidência:** Commit `0fc9c03` registrado na página oficial de [Releases](https://github.com/flaskbb/flaskbb/releases).
   - **Impacto:** Atualização estrutural para Flask 2.0 e SQLAlchemy 1.4, migração do Bootstrap 3 para Bootstrap 5, remoção completa do jQuery (reescrita em JavaScript puro) e substituição do editor antigo pelo *GitHub-Markdown-Toolbar*.

3. **Reescrita da Busca, Suporte a `htmx`/Docker e Endurecimento de Segurança (Releases `v3.0.0` e `v3.0.1`):**
   - **Evidência:** Commits `c195a4c` (`v3.0.0`) e `9e70803` (`v3.0.1`), PRs `#464`, `#466`, `#508` e avisos de segurança (`GHSA-gg9m-mm8v-fx2m`, `GHSA-8354-mf4x-3cmf`) na página oficial de [Releases](https://github.com/flaskbb/flaskbb/releases).
   - **Impacto:** Substituição do motor de busca *Whoosh* por busca *Full-Text* nativa em SQLite/PostgreSQL, migração das configurações de `pickle` para JSON tipado, adoção de `htmx` e suporte oficial a Docker, além de correções de controle de acesso e bloqueio de inicialização com `SECRET_KEY` insegura na `v3.0.1`.

## Processo de Desenvolvimento e Práticas
O FlaskBB não segue um modelo engessado tradicional (como o Cascata), mas aplica práticas consolidadas de **Desenvolvimento Ágil** e **Engenharia de Software Moderna** voltadas para projetos *Open Source*:

1. **Integração e Entrega Contínua (CI/CD):** O projeto utiliza automação via GitHub Actions — inclusive para gerar e publicar os artefatos oficiais das releases (`github-actions released this`, gerando pacotes `.whl`, `.tar.gz` e imagens Docker no `ghcr.io`). A cada *commit* ou *Pull Request*, suítes de testes (`pytest`) e verificadores de código (`flake8`, `mypy`) validam a integridade do sistema antes da integração.
2. **Desenvolvimento Incremental com Versionamento Semântico (*SemVer*):** A evolução do software ocorre de forma iterativa e controlada através de versões bem delimitadas (`v1.0` $\rightarrow$ `v2.0` $\rightarrow$ `v2.1.0` $\rightarrow$ `v2.2.0` $\rightarrow$ `v2.2.1` $\rightarrow$ `v3.0.0` $\rightarrow$ `v3.0.1`), separando grandes mudanças arquiteturais (*major/minor*) de correções rápidas de bugs e segurança (*patches*).
3. **Revisão por Pares (*Code Review*) e Gestão de Vulnerabilidades:** Nenhuma alteração entra diretamente na linha principal sem passar por *Pull Requests* rastreáveis (como evidenciado pelos PRs referenciados nas releases) e pela triagem formal de falhas de segurança documentadas via *GitHub Security Advisories* (`GHSA`).
