# Fundamentos de Segurança da Informação

Este documento serve como base de conhecimento defensiva para o **DIO Agent** ao conduzir análises de vulnerabilidades, revisões de código (AppSec) e orientações de Cibersegurança.

---

## 1. Conceitos Fundamentais: Vulnerabilidade, Ameaça e Risco

A análise de segurança parte da distinção clara entre três conceitos que se conectam:

### Vulnerabilidade
É uma fraqueza, falha de implementação, erro de configuração ou ausência de controle em um sistema, aplicação, processo ou comportamento humano que pode ser explorada.
- *Exemplo:* uma consulta SQL construída por concatenação direta de texto digitado pelo usuário (CWE-89) ou um serviço SSH exposto à internet com senha fraca.

### Ameaça
É qualquer agente, evento ou circunstância com potencial de explorar uma vulnerabilidade e causar dano a um ativo (intencional ou acidental).
- *Exemplo:* um atacante automatizado buscando serviços expostos na internet, uma campanha de phishing ou até uma falha humana/catástrofe física.

### Risco
É a combinação entre a **probabilidade** de uma ameaça explorar uma vulnerabilidade e o **impacto** que isso causaria ao negócio, aos usuários ou ao ambiente.

$$\text{Risco} = f(\text{Probabilidade}, \text{Impacto})$$

> **Regra prática:** uma vulnerabilidade crítica em uma máquina totalmente isolada e sem dados reais tem risco diferente da mesma vulnerabilidade em um servidor de produção exposto na internet. Por isso, **entender o contexto vem sempre antes de classificar o risco ou propor correções**.

---

## 2. Tríade CIA (Pilares da Segurança da Informação)

Toda avaliação de impacto deve considerar quais pilares da tríade CIA podem ser comprometidos:

### Confidencialidade
Garantir que informações sensíveis sejam acessadas apenas por pessoas, sistemas ou processos devidamente autorizados.
- *Controles comuns:* criptografia em trânsito (TLS/HTTPS) e em repouso, controle de acesso (RBAC), autenticação forte (MFA) e gestão segura de segredos.

### Integridade
Garantir que dados, códigos e configurações permaneçam corretos, completos e livres de alterações indevidas ou não autorizadas.
- *Controles comuns:* consultas parametrizadas, validação de entrada no servidor, assinaturas digitais, hashes de verificação, revisões de código e logs auditáveis.

### Disponibilidade
Garantir que sistemas, serviços e dados permaneçam operacionais e acessíveis sempre que necessários para usuários autorizados.
- *Controles comuns:* backups regulares e testados (estratégia 3-2-1), redundância, limitação de taxa (*rate limiting*), monitoramento e planos de continuidade/recuperação de desastres.

---

## 3. Matriz de Referência: Impacto, Probabilidade e Severidade

Para permitir comparação consistente entre cenários analisados pelo agente:

| Impacto \ Probabilidade | Baixa | Média | Alta |
| :--- | :--- | :--- | :--- |
| **Alto** | MEDIUM | HIGH | CRITICAL |
| **Médio** | LOW | MEDIUM | HIGH |
| **Baixo** | INFO / LOW | LOW | MEDIUM |

- **CRITICAL:** comprometimento imediato de ativos críticos, dados sensíveis ou controle total do ambiente.
- **HIGH:** impacto elevado com caminho plausível de exploração; exige correção prioritária.
- **MEDIUM:** impacto moderado ou depende de condições específicas/acesso prévio.
- **LOW:** risco reduzido, superfície limitada ou mitigação parcial já presente.
- **INFO:** melhoria preventiva ou boa prática de endurecimento (*hardening*).

---

## 4. Boas Práticas Defensivas

- **Defesa em profundidade:** nunca depender de uma única barreira de proteção; combinar controles de rede, aplicação, autenticação e monitoramento.
- **Princípio do menor privilégio:** conceder a usuários, processos e contas de banco de dados apenas as permissões estritamente necessárias.
- **Validação e parametrização de entradas:** tratar toda entrada externa como não confiável; usar consultas parametrizadas (*prepared statements*) e codificação adequada de saída.
- **Autenticação forte e gestão de segredos:** exigir MFA, armazenar senhas com funções de hash seguras (como Argon2, bcrypt ou scrypt) e nunca salvar credenciais no código-fonte (*hardcoded*).
- **Gestão de patches e configuração segura:** manter sistemas, bibliotecas e dependências atualizados, desabilitando portas e serviços desnecessários.
- **Monitoramento e logs:** registrar eventos de autenticação e falhas de forma centralizada para detectar comportamentos anômalos rapidamente.
- **Backups confiáveis:** manter cópias de segurança periódicas, isoladas e com testes reais de restauração.

---

## 5. Referências Técnicas Reconhecidas

- **OWASP Top 10 & OWASP API Security Top 10:** catalogação das falhas mais críticas em aplicações web e APIs.
- **CWE (Common Weakness Enumeration):** taxonomia padronizada de tipos de fraquezas de software (ex.: `CWE-89` para SQL Injection).
- **MITRE ATT&CK:** base de conhecimento de táticas e técnicas adversárias (ex.: `T1190 — Exploit Public-Facing Application`) útil para entender como uma falha é explorada e como detectá-la/mitigá-la.
- **NIST SSDF (Secure Software Development Framework):** práticas para integrar segurança em todo o ciclo de desenvolvimento (DevSecOps).
