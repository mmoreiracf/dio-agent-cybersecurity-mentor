# 🛡️ DIO Agent — Mentor Especializado em Cibersegurança

> Especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) desenvolvida para o **Desafio de Projeto da DIO**, transformando o agente em um mentor consultivo de **Cibersegurança (AppSec e Defesa)** por meio de skills, base de conhecimento e persona — sem treinar nenhum modelo.

---

## 🎯 O que foi construído neste desafio

A partir do repositório base `dio-agent`, o agente foi especializado para **pensar como um profissional de segurança**: em vez de entregar respostas prontas ou comandos genéricos, ele primeiro **entende o contexto**, avalia **impacto (Tríade CIA), probabilidade e severidade** em formato padronizado e orienta a correção defensiva.

### Principais adições e evoluções implementadas

| Componente | Arquivo | O que faz |
| :--- | :--- | :--- |
| **Skill de Análise de Vulnerabilidades** | [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) e [`README.md`](skills/vulnerability-analysis/README.md) | Roteiro defensivo em 4 etapas: coleta obrigatória de contexto, inspeção técnica, relatório padronizado (**Impacto × Probabilidade × Severidade**, OWASP/CWE/MITRE ATT&CK) e validação da mitigação. |
| **Skill Extra — Trilha de Cibersegurança** | [`skills/cybersecurity-study-path/SKILL.md`](skills/cybersecurity-study-path/SKILL.md) e [`README.md`](skills/cybersecurity-study-path/README.md) | Evolução sugerida no desafio: monta uma trilha progressiva em 4 fases para quem quer iniciar ou evoluir em Blue Team, AppSec/DevSecOps, Red Team ou Cloud Security. |
| **Base de Conhecimento de Segurança** | [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Fundamentos de vulnerabilidade, ameaça e risco, Tríade CIA completa (Confidencialidade, Integridade e Disponibilidade), matriz de severidade, boas práticas defensivas e referências técnicas. |
| **Especialização da Persona** | [`agent/persona.md`](agent/persona.md) | Incorpora postura de mentor consultivo e defensivo em Segurança da Informação. |
| **Registro no Agente** | [`AGENTS.md`](AGENTS.md) | Registra a base `security-basics.md` e as novas skills diretamente na tabela oficial de skills do agente. |
| **Validação Prática (Exemplos)** | [`examples/app_seguro.py`](examples/app_seguro.py) e [`examples/analise-cenarios.md`](examples/analise-cenarios.md) | Documentação da mitigação de SQL Injection (`CWE-89` / `T1190`) com consulta parametrizada e do cenário de servidor Ubuntu exposto na internet. |

---

## 🚀 Como executar o agente

### 1️⃣ Escolha um harness compatível com `AGENTS.md`

| Harness | Documentação oficial |
| :--- | :--- |
| Hermes (usado nas aulas) | https://hermes-agent.nousresearch.com/docs |
| Google Antigravity | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |

### 2️⃣ Clone o repositório e abra o terminal na raiz do projeto

```bash
git clone https://github.com/mmoreiracf/dio-agent-cybersecurity-mentor.git
cd dio-agent-cybersecurity-mentor
```

> [!IMPORTANT]
> **Cuidado importante ao usar o Hermes:** abra o terminal **dentro da pasta raiz do projeto** (a pasta onde está o arquivo `AGENTS.md`) antes de rodar o comando `hermes`. Se executar em outro diretório, o harness não encontrará `AGENTS.md`, `agent/` e `skills/`.

---

## 🧩 Skills disponíveis no agente

| Skill | Para que serve | Experimente pedir |
| :--- | :--- | :--- |
| **[Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md)** 🆕 | Analisa vulnerabilidades de código/infra, pergunta contexto antes e classifica Impacto, Probabilidade e Severidade | *"Tenho um servidor Ubuntu de laboratório exposto na internet, quais riscos devo avaliar?"* |
| **[Trilha de Cibersegurança](skills/cybersecurity-study-path/SKILL.md)** 🆕 | Monta uma trilha de estudos progressiva em Segurança da Informação (Blue Team, AppSec, Red Team, Cloud) | *"Quero migrar de desenvolvimento para AppSec com 6h/semana, monta uma trilha?"* |
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | *"Quero concluir este Bootcamp em 2 meses, me ajuda?"* |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | *"Travei nesse desafio, me ajuda?"* |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | *"Não entendi a diferença entre vulnerabilidade, ameaça e risco."* |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | *"Qual a versão atual do OWASP Top 10?"* |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | *"O que falta no meu GitHub para uma vaga júnior?"* |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | *"Qual Formação AI Builder combina comigo?"* |

---

## 📝 Modelos de prompt para testar as skills de Segurança

### 🔍 Revisão AppSec de Código
```text
Atue como especialista em AppSec e analise o código de login abaixo.
Identifique possíveis vulnerabilidades, explique o risco, cite a referência (OWASP / CWE / MITRE ATT&CK),
classifique Impacto, Probabilidade e Severidade e me oriente na correção segura.
```

### 🌐 Análise Contextual de Infraestrutura
```text
Tenho um servidor Ubuntu de laboratório exposto na internet.
Quero avaliar os riscos e entender o que priorizar antes de mexer nas configurações.
```

### 🧭 Trilha de Estudos em Cibersegurança
```text
Quero montar uma trilha de estudos em cibersegurança.
- Minha base atual: [ex: conheço lógica e Python básico, pouco de redes/Linux]
- Área de interesse: [Blue Team, AppSec/DevSecOps, Red Team, ainda explorando]
- Tempo disponível: [ex: 1 hora por dia]
```

---

## 🗂️ Estrutura do repositório

```text
dio-agent-cybersecurity-mentor/
├── README.md                                   Documentação principal do desafio
├── AGENTS.md                                   Definição do agente e tabela oficial de skills
├── CLAUDE.md                                   Atalho para o Claude Code
├── agent/
│   ├── persona.md                              Personalidade e especialização em Segurança
│   └── knowledge/
│       ├── dio-platform.md                     Estrutura da plataforma DIO
│       ├── learning-experiences.md             Experiências educacionais da DIO
│       └── security-basics.md                  🆕 Fundamentos de Segurança, Tríade CIA e matriz de risco
├── skills/
│   ├── README.md                               Guia de criação de skills
│   ├── vulnerability-analysis/                 🆕 Skill principal de análise de vulnerabilidades
│   │   ├── SKILL.md
│   │   └── README.md
│   ├── cybersecurity-study-path/               🆕 Skill de evolução: trilha em cibersegurança
│   │   ├── SKILL.md
│   │   └── README.md
│   ├── ai-builder-path/
│   ├── explain-concept/
│   ├── portfolio-review/
│   ├── study-plan/
│   ├── unblock-challenge/
│   └── web-search/
├── examples/                                   🆕 Exemplos práticos e cenários validados
│   ├── app_seguro.py                           Login Python mitigado contra SQL Injection (CWE-89)
│   └── analise-cenarios.md                     Registro da análise AppSec e do cenário Ubuntu
└── docs/
    ├── glossary.md                             Glossário de termos
    └── youcom-mcp.md                           Como conectar a busca do You.com
```

---

## 💬 Créditos e Referência

Projeto desenvolvido com base no repositório oficial **[digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent)** como entrega do desafio de especialização de agentes em Cibersegurança na **DIO**.
