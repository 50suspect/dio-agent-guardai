# 🛡️ GuardAI — Agente Especialista em AppSec e Análise de Vulnerabilidades

Projeto desenvolvido para o desafio final do Bootcamp de Cibersegurança da **Digital Innovation One (DIO)**, evoluindo o repositório base [`digitalinnovationone/dio-agent`](https://github.com/digitalinnovationone/dio-agent) para atuar como um **mentor defensivo de Cibersegurança e AppSec** rodando sobre o **Hermes Agent** — sem treinar nenhum modelo, especializando o comportamento exclusivamente por meio de arquivos em Markdown.

---

## 🎯 Especialização Aplicada e Por Quê

Agentes genéricos tendem a despejar comandos prontos sem avaliar o ambiente, o que em segurança da informação pode gerar falsos positivos ou até riscos operacionais.

O **GuardAI** foi especializado para agir como um profissional de AppSec/Segurança Defensiva:
1. **Pergunta o contexto antes de agir** (ativo, exposição, criticidade, ambiente de lab vs. produção).
2. **Avalia risco com critério** (Impacto, Probabilidade e Severidade, apoiado na tríade CIA — Confidencialidade, Integridade e Disponibilidade).
3. **Orienta correções seguras e defensivas**, citando referências como **MITRE ATT&CK** e boas práticas de codificação segura, sem fornecer exploits destrutivos.

---

## 📂 Arquivos Criados e Alterados

| Arquivo | Tipo | Papel no Agente |
| :--- | :---: | :--- |
| `skills/vulnerability-analysis/SKILL.md` | Criado | Roteiro defensivo passo a passo para análise de vulnerabilidades (com `name`, `description`, regras de contexto e formato padronizado de relatório). |
| `skills/vulnerability-analysis/README.md` | Criado | Documentação humana explicando o propósito e uso da skill `vulnerability-analysis`. |
| `agent/knowledge/security-basics.md` | Criado | Base de conhecimento com conceitos de vulnerabilidade, ameaça, risco, tríade CIA e boas práticas defensivas. |
| `agent/persona.md` | Alterado | Adição da postura e diretrizes de mentor de Cibersegurança / AppSec. |
| `AGENTS.md` | Alterado | Registro da skill `vulnerability-analysis` na tabela `## Skills` e diretrizes de acionamento em `## Security Skills`. |
| `agent/app.py` | Criado | Script Python de laboratório usado para testar detecção de **SQL Injection** e posterior validação após mitigação com consultas parametrizadas (`sqlite3`). |

---

## ✨ Melhoria Implementada

Além de reproduzir o fluxo completo da aula (SQL Injection → correção parametrizada → criação da skill, conhecimento e persona → cenário de servidor Ubuntu de laboratório), foi implementada a seguinte evolução:

* **Relatório Padronizado de Análise de Vulnerabilidades:** A skill `vulnerability-analysis` exige uma saída estruturada e comparável contendo **Contexto, Vulnerabilidade/MITRE ATT&CK, Impacto, Probabilidade, Severidade Final e Mitigação Defensiva**, facilitando a priorização de correções entre diferentes cenários (código vulnerável e infraestrutura).

---

## 🚀 Como Rodar o Agente no Hermes

### 1. Pré-requisitos
* **Windows PowerShell** (ou terminal compatível)
* **Git** e **VS Code**
* **Hermes Agent** instalado

### 2. Instalar o Hermes Agent (Windows PowerShell)
```powershell
iex (irm https://hermes-agent.nousresearch.com/install.ps1)
```
Durante o assistente inicial, selecione um provedor de modelo (ex.: `Nous • free tier`) e o terminal backend `local`.

### 3. Clonar e executar na pasta do projeto
> ⚠️ **Importante:** execute o `hermes` sempre **dentro da raiz do repositório**, para que ele carregue o `AGENTS.md`, `agent/` e `skills/`.

```powershell
git clone https://github.com/50suspect/dio-agent-guardai.git
cd dio-agent-guardai
hermes
```

### 4. Exemplos de prompts para testar
* **Análise de código (`app.py`):**
  > *"Analise o arquivo `agent/app.py` usando a skill `vulnerability-analysis` e verifique se há vulnerabilidades de SQL Injection."*
* **Cenário de infraestrutura (perguntas de contexto antes de agir):**
  > *"Tenho um servidor Ubuntu de laboratório exposto na internet. Como devo analisar possíveis vulnerabilidades?"*

---

## 📸 Evidências dos Testes

*(As capturas de tela da análise do `app.py`, das perguntas de contexto feitas pelo agente no cenário do servidor Ubuntu e do uso da skill estão organizadas na pasta `/images`).*

---

## ⚠️ Aviso Ético
Todos os testes realizados neste projeto utilizaram exclusivamente código próprio (`agent/app.py`) e cenários fictícios/de laboratório, com foco estritamente educacional e defensivo.

---

## 👨‍💻 Autor
* **Matheus Uliana** — Engenharia de Computação | Pós-graduando em Engenharia de Software e MBA em Segurança da Informação  
* [LinkedIn](https://www.linkedin.com/in/matheus-uliana-2a7192249/)