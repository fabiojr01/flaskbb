# Software Archaeology — FlaskBB (CSI412 – Engenharia de Software I)

Trabalho Prático da disciplina **CSI412 – Engenharia de Software I** (UFOP / ICEA / DECSI — Semestre 2026/2), ministrada pelo Prof. Igor Muzetti Pereira.

## Integrantes
- **Fábio Júnior** (`@fabiojr01`)
- **Ryan Lopes de Aquino** (`@ryanlopesd`)

## Software Analisado
- **Nome:** FlaskBB — sistema de fórum open source e self-hosted desenvolvido em Python sobre o framework Flask, distribuído sob licença permissiva **BSD 3-Clause**.
- **Repositório original:** https://github.com/flaskbb/flaskbb
- **Repositório da dupla (fork):** https://github.com/fabiojr01/flaskbb

## Objetivo do Trabalho
Investigar e compreender um software livre existente (*Software Archaeology*) a partir de evidências reais no código-fonte, histórico do GitHub e execução local — reconstruindo requisitos, processo de desenvolvimento e diagramas UML — para planejar, justificar e implementar uma evolução experimental de forma controlada.

## Resumo da Proposta de Evolução (MVP)
Foi identificado um problema de usabilidade em discussões extensas: o leitor não sabe previamente quanto tempo levará para ler a postagem principal antes de engajar no tópico.

Como **Produto Mínimo Viável (MVP)**, implementamos um **indicador dinâmico de tempo estimado de leitura** (`⏱️ X min de leitura`) no cabeçalho dos tópicos:
- Cálculo baseado na média de **200 palavras por minuto** com arredondamento para cima (`math.ceil`), ignorando sintaxe Markdown e blocos de código (`flaskbb/utils/helpers.py`).
- Registro como filtro Jinja2 (`reading_time`) em `flaskbb/app.py` e exibição no template `flaskbb/templates/forum/topic.html`, sem necessidade de alterações ou migrações no banco de dados.
- Validação com **5 testes unitários automatizados** (`tests/unit/test_reading_time.py`) e revisão por pares no Pull Request [#1](https://github.com/fabiojr01/flaskbb/pull/1).

## Estrutura do Repositório
- `01-discovery/` — Visão geral do software, personas e JTBD
- `02-processo/` — Histórico de evolução e análise crítica do processo de desenvolvimento
- `03-requisitos/` — Requisitos funcionais, não funcionais, histórias de usuário e cenários BDD
- `04-uml/` — Diagramas UML (Contexto, Classes, Pacotes, Atividades e Sequência)
- `05-evolucao/` — Proposta formal de evolução, definição do MVP e análise de impacto
- `06-implementacao/` — Registro da intervenção prática, link do PR e evidências de testes
- `07-etica/` — Discussão de questões éticas e responsabilidade do engenheiro de software
- `08-ia/` — Registro do uso de ferramentas de Inteligência Artificial (`ia.md`)

## Como Executar a Intervenção Localmente (Windows / PowerShell)

### 1. Clonar o repositório e preparar o ambiente virtual
```powershell
git clone [https://github.com/fabiojr01/flaskbb.git](https://github.com/fabiojr01/flaskbb.git)
cd flaskbb
python -m venv venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\venv\Scripts\Activate.ps1
```

### 2. Instalar as dependências do projeto
```powershell
pip install -e .
```

### 3. Inicializar o banco de dados local (SQLite)
O arquivo `flaskbb.cfg` já está adaptado para execução local no Windows com banco **SQLite** (`flaskbb.sqlite`) e cache em memória (`SimpleCache` / `memory://`), dispensando servidor Redis externo. Na primeira execução, inicialize o banco e crie o usuário administrador:
```powershell
flaskbb --config flaskbb.cfg install
```

### 4. Executar o servidor de desenvolvimento
```powershell
flaskbb --config flaskbb.cfg run --debug
```
Acesse `http://127.0.0.1:5000` no navegador, abra ou crie um tópico no fórum e observe o indicador de tempo estimado de leitura exibido ao lado do título.

### 5. Executar os testes unitários da evolução
Instale o `pytest` no ambiente virtual (caso ainda não esteja instalado) e rode os testes da funcionalidade:
```powershell
pip install pytest
pytest --noconftest -o addopts="" tests/unit/test_reading_time.py
```
*(As flags `--noconftest` e `-o addopts=""` isolam a execução dos testes unitários das dependências externas da suíte legada, como `responses` e `pytest-xdist`.)*
