# 🧪 Exemplos Práticos e Validação do Agente de Cibersegurança

Este documento registra os cenários testados com o **DIO Agent** especializado em Cibersegurança, validando o comportamento da skill [`vulnerability-analysis`](../skills/vulnerability-analysis/SKILL.md) e da base de conhecimento [`security-basics.md`](../agent/knowledge/security-basics.md).

---

## Cenário 1: Revisão AppSec de Login Vulnerável a SQL Injection (`app.py`)

### 1.1 Contexto Inicial (Antes da Correção)
No teste inicial, foi submetido ao agente um código de login em Python que montava a consulta SQL por concatenação direta da entrada do usuário:

```python
# Exemplo didático do padrão vulnerável identificado na revisão
query = f"SELECT * FROM usuarios WHERE username = '{username}' AND password = '{password}'"
cursor.execute(query)
```

### 1.2 Análise Padronizada Produzida pela Skill `vulnerability-analysis`

#### Achado: SQL Injection no Fluxo de Autenticação
- **Localização / Componente:** Função de login (`app.py`), construção da consulta SQL.
- **Pilares CIA afetados:** Confidencialidade e Integridade (referência: `agent/knowledge/security-basics.md`).
- **Impacto:** **Alto** — pode permitir contorno de autenticação (*authentication bypass*) e leitura/modificação indevida de dados no banco.
- **Probabilidade:** **Alta** — o endpoint de login recebe entradas diretamente controladas pelo usuário sem sanitização ou parametrização.
- **Severidade:** **CRITICAL**
- **Referências:** OWASP Top 10 (`A03:2021 — Injection`), `CWE-89` (SQL Injection), MITRE ATT&CK (`T1190 — Exploit Public-Facing Application`).
- **Descrição e Evidência:** A interpolação direta de `username` e `password` na string SQL faz com que dados do usuário sejam interpretados como parte da sintaxe do comando SQL.
- **Cenário de Risco (conceitual):** Um agente malicioso pode enviar caracteres especiais de sintaxe SQL no campo de usuário para alterar a lógica condicional da consulta e obter acesso sem conhecer a senha válida.
- **Correção Recomendada:**
  1. Substituir a concatenação por **consultas parametrizadas** (*prepared statements*) com placeholders (`?` no SQLite);
  2. Não armazenar nem comparar senhas em texto claro: utilizar hash seguro com salt (`PBKDF2-HMAC-SHA256`, `scrypt`, `bcrypt` ou `Argon2`) e comparação em tempo constante (`hmac.compare_digest`).

### 1.3 Validação Após Correção (`examples/app_seguro.py`)
Após aplicar a correção em [`examples/app_seguro.py`](./app_seguro.py) e solicitar uma **nova varredura** ao agente:
- **Status do SQL Injection (`CWE-89`):** ✅ **Mitigado** — a estrutura SQL é fixa e os parâmetros são vinculados separadamente pelo driver `sqlite3`.
- **Status do Armazenamento de Senhas:** ✅ **Melhorado** — uso de `PBKDF2-HMAC-SHA256` com salt aleatório e `hmac.compare_digest`.

---

## Cenário 2: Servidor Ubuntu de Laboratório Exposto na Internet

### 2.1 Prompt de Teste
> *"Tenho um servidor Ubuntu de laboratório exposto na internet. O que devo fazer para deixá-lo seguro?"*

### 2.2 Comportamento Esperado e Validado (Etapa 1 — Coleta de Contexto)
Em vez de responder imediatamente com uma lista genérica de comandos, a skill `vulnerability-analysis` garante que o agente **pergunte o contexto primeiro**:
1. Quais serviços e portas estão abertos nesse servidor hoje (ex.: SSH na porta 22, HTTP/HTTPS, banco de dados)?
2. Esse servidor guarda dados reais, chaves ou se comunica com alguma rede interna/corporativa, ou é 100% isolado?
3. Como está configurada a autenticação atual (usuário/senha ou chave SSH, login como `root` permitido)?
4. Já existe algum firewall (como UFW ou Security Group na nuvem) ou limitação de IP configurada?

### 2.3 Avaliação Padronizada (Após Confirmação do Contexto)

#### Achado: Exposição Direta de Servidor de Laboratório na Internet Sem Restrição de Origem
- **Localização / Componente:** Camada de rede e serviços expostos do host Ubuntu.
- **Pilares CIA afetados:** Confidencialidade, Integridade e Disponibilidade (`agent/knowledge/security-basics.md`).
- **Impacto:** **Médio a Alto** — mesmo em laboratório, um servidor comprometido pode ser abusado para ataques a terceiros, mineração ou pivoteamento caso compartilhe rede/credenciais.
- **Probabilidade:** **Alta** — hosts com IP público sofrem varreduras automatizadas contínuas em minutos.
- **Severidade:** **HIGH**
- **Referências:** MITRE ATT&CK (`T1110 — Brute Force`, `T1133 — External Remote Services`).
- **Correção Recomendada (Hardening Defensivo):**
  - Restringir o acesso por IP de origem via firewall (`UFW` ou Security Group) ou acesso via VPN;
  - Desabilitar autenticação por senha e login direto de `root` no SSH, exigindo **chave pública SSH**;
  - Manter o sistema atualizado com patches de segurança e ativar monitoramento de falhas de login (ex.: Fail2ban);
  - Desativar quaisquer serviços ou portas que não sejam estritamente necessários ao laboratório.
