# Evolução e Processo de Software

## 3 Marcos Históricos de Evolução
A partir da análise do histórico de *Releases*, *Issues* e *Commits* do repositório oficial do FlaskBB, destacam-se três momentos cruciais da evolução da arquitetura do projeto:
1. **Adoção do Sistema de Plugins (Pluggy):** Implementação de uma arquitetura estendível utilizando a biblioteca *pluggy*. Isso permitiu acoplar novos recursos, temas e portais sem a necessidade de modificar o núcleo (*core*) do sistema.
2. **Modernização da Camada de Banco de Dados:** Refatoração e migração profunda das consultas legadas para suportar o padrão moderno da biblioteca SQLAlchemy (transição para a sintaxe da versão 2.0).
3. **Atualização do Pipeline de Frontend:** Adoção do ecossistema Webpack e npm para orquestrar o processo de *build* e compilação de *assets* estáticos (CSS/JavaScript), modernizando a gestão de temas da interface.

## Processo de Desenvolvimento e Práticas
O FlaskBB não adota um modelo engessado tradicional (como o Cascata), mas incorpora fortemente práticas de **Desenvolvimento Ágil** alinhadas à realidade colaborativa do modelo *Open Source*. Foram observadas e analisadas criticamente três práticas fundamentais no repositório:
1. **Integração Contínua (CI):** O projeto emprega fluxos automatizados (*workflows*) através do GitHub Actions. Toda vez que um novo *commit* é enviado, baterias de testes automatizados (via *pytest*) e validadores de qualidade de código (*flake8* e *mypy*) são executados instantaneamente. Isso garante estabilidade e evita regressões no software.
2. **Desenvolvimento Incremental:** O ciclo de vida do fórum é guiado por entregas fracionadas e seguras usando o Versionamento Semântico (*SemVer*). As novas funcionalidades e correções são planejadas em *milestones* e entregues de maneira incremental (ex.: atualizações da v2.x para v3.x), entregando valor contínuo sem quebrar as instâncias da comunidade.
3. **Revisão por Pares (Code Review) via Pull Requests:** A governança do projeto utiliza uma abordagem *Trunk-based* moderada: nenhum código entra diretamente na ramificação principal. Todo e qualquer ajuste, por menor que seja, exige a abertura de um *Pull Request* (PR), que passa obrigatoriamente por uma revisão crítica de arquitetura e segurança pelos mantenedores antes de ser integrado (merge).
