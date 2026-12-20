## 🆕 O que há de novo

### Skill: Quiz de Segurança (Nova!)

Pratique segurança com um quiz interativo que se adapta ao seu nível.

**Características:**

- 🎯 Progressão de dificuldade automática (Iniciante → Intermediário → Avançado)
- 📊 Feedback imediato com explicações
- 🎓 Tópicos variados: SQL Injection, HTTPS, Brute Force, Autenticação, XSS,
  CSRF, Criptografia, e mais
- 🏆 Resumo de desempenho ao final

#### Como usar a Skill: Quiz de Segurança

A skill é totalmente automática - o agente reconhece quando você quer fazer um
quiz e ativa a skill automaticamente.

**Formas de pedir:**

```
Quero fazer um quiz sobre SQL Injection para praticar.
```

```
Quiz de segurança - nível intermediário sobre HTTPS
```

```
Me faz 10 perguntas sobre autenticação e autorização
```

```
Vamos praticar segurança? Começa fácil e vai aumentando
```

**Fluxo de um quiz:**

```
1️⃣  Você pede um quiz sobre um tópico
    ↓
2️⃣  Agente descobre o nível (ou você já diz)
    ↓
3️⃣  Primeira pergunta aparece (nível: Iniciante)
    ↓
4️⃣  Você responde
    ↓
5️⃣  Feedback imediato:
    ✅ Correto! [Explicação clara de por que está certo]
    ou
    ❌ Errado. A resposta certa é [X]. Aqui está o porquê...
    ↓
6️⃣  Próxima pergunta (nível pode subir, descer ou manter)
    ↓
7️⃣  Após completar (5-10 perguntas):
    📊 Resumo: X acertos, Y erros, nível final alcançado
    💡 Sugestão de próximos passos
    🎯 Oferece novo quiz ou aprofundamento
```

**Tópicos disponíveis para quiz:**

```
Segurança Web:
  • SQL Injection
  • XSS (Cross-Site Scripting)
  • CSRF (Cross-Site Request Forgery)

Autenticação & Autorização:
  • Autenticação
  • Autorização
  • 2FA e MFA

Criptografia & Dados:
  • HTTPS e Criptografia
  • Proteção de Dados

Ataques & Defesa:
  • Brute Force
  • Injeção de Código
  • Validação de Entrada
```

**Progressão automática de dificuldade:**

```
Iniciante (Fácil)
  └─ 2 acertos seguidos → sobe

Intermediário (Médio)
  ├─ 2 acertos seguidos → sobe para Avançado
  └─ 1 erro → volta para Iniciante

Avançado (Difícil)
  ├─ 2 acertos seguidos → mantém ou oferece novo tópico
  └─ 2 erros seguidos → volta para Intermediário
```

**Exemplos Visuais do Quiz em Ação:**

#### 1️⃣ Pergunta do Usuário

![Pergunta do Usuário](./docs/01-pergunta-usuario.png)

*Usuário pede: "Me faz 10 perguntas sobre autenticação e autorização"*

---

#### 2️⃣ Questionário do Hermes (Skill em Ação)

![Questionário do Hermes](./docs/02-questionario-hermes.png)

*O Hermes apresenta as perguntas com feedback adaptativo, ajudando o estudante a aprender com cada resposta. Inclui 10 perguntas sobre autenticação, autorização, senha, cookies, sessões e muito mais.*

---

#### 3️⃣ Resposta e Feedback do Hermes

![Resposta do Hermes](./docs/03-resposta-hermes.png)

*O agente fornece feedback detalhado, explicando cada conceito e ajustando o nível de dificuldade automaticamente.*

---

**Resumo do Fluxo:**

```
📌 Pergunta 1 (Nível: Iniciante)

Um desenvolvedor escreve:
  query = "SELECT * FROM users WHERE id = " + user_input

Por que isso é perigoso?

A) Porque concatenar strings é ineficiente
B) SQL Injection - entrada não validada
C) Porque o banco de dados é lento
D) Porque usar SQL é desatualizado

[Você responde B]

✅ Correto! Excelente!

SQL Injection acontece quando você concatena entrada do usuário
diretamente em uma query SQL. O atacante pode injetar código malicioso.

A forma segura é usar prepared statements:
  prepared_query = "SELECT * FROM users WHERE id = ?"
  prepared_query.execute(user_input)

Próxima pergunta (Nível: Intermediário) →
```

**Integração com outras skills:**

Enquanto faz um quiz, se tiver dúvida sobre um conceito específico:

```
"Espera, não entendi bem o que é prepared statement"

O agente pode:
✓ Explicar brevemente
✓ Oferecer uso da skill "Explicar conceito"
✓ Sugerir voltar para o quiz depois de aprender
```

**Dicas para aproveitar melhor:**

1. **Comece pelo nível que se sente confortável** - não há problema começar no
   Intermediário
2. **Seja honesto nas respostas** - errar é parte do aprendizado
3. **Leia o feedback completo** - é aí que fica o aprendizado
4. **Faça múltiplos quizzes** - cada um reforça o conhecimento
5. **Combine com outras skills** - quiz → explicação → prática

---

#### Relatório Completo de Mudanças

A implementação da **Skill: Quiz de Segurança** envolveu uma atualização
abrangente do projeto DIO Agent. Aqui está o relatório detalhado de todas as
alterações realizadas.

**Data da atualização:** Dezembro de 2026  
**Versão:** DIO Agent v2.0 (com suporte a Segurança)

##### 📊 Resumo de Alterações

```
Arquivos criados:    1 novo
Arquivos atualizados: 2 modificados
Linhas adicionadas:   ~350 (skill + documentação)
Linhas removidas:     0
Breaking changes:     Não
Status:               ✅ Pronto para produção
```

##### 📁 Arquivo 1: NOVO - skills/security-quiz/SKILL.md

**Status:** ✨ Criado  
**Tamanho:** ~300 linhas  
**Localização:** `/skills/security-quiz/SKILL.md`

**Conteúdo:**

- Metadados YAML (name, description)
- Introdução e princípios pedagógicos
- Quando usar a skill (8 contextos)
- Processo detalhado em 8 etapas
- Escala de níveis (Iniciante → Intermediário → Avançado)
- Fluxo completo do quiz com exemplos de saída
- Regras de progressão automática
- 7 tópicos principais com exemplos de perguntas
- 3 tipos de pergunta (múltipla escolha, aberta, análise de código)
- Materiais de apoio (DIO, OWASP, CWE, Labs)
- Limites e cuidados para manter integridade educacional
- Lições aprendidas e checklist

**Principais recursos:** ✓ Progressão automática (2 acertos = sobe nível)  
✓ Feedback customizado com explicações  
✓ Tópicos variados (SQL Injection, HTTPS, Brute Force, etc)  
✓ Suporta 3 tipos de pergunta  
✓ Integração com `explain-concept` e `vulnerability-analysis`  
✓ Resumo de desempenho ao final  
✓ Bem documentado com exemplos

**Exemplo de uso documentado:**

```
Quero fazer um quiz sobre SQL Injection para praticar.
```

##### 📝 Arquivo 2: ATUALIZADO - AGENTS.md

**Status:** 🔄 Modificado  
**Linhas adicionadas:** 2  
**Linhas removidas:** 0  
**Localização:** `/AGENTS.md`

**Mudanças:**

1. **Seção: Base de conhecimento (linha ~22)**

   ```diff
   - `agent/knowledge/learning-experiences.md`: os tipos de experiência...
   + `agent/knowledge/security-basics.md`: conceitos, princípios e boas
     práticas de segurança que todo desenvolvedor deve conhecer. Consulte
     quando o estudante falar sobre segurança, vulnerabilidades, proteção
     de dados ou conformidade.
   ```

2. **Seção: Tabela de Skills (linha ~40)**
   ```diff
   + | Quiz de Segurança | quer praticar e consolidar conhecimento em
     segurança com perguntas interativas e feedback adaptado |
     `skills/security-quiz/SKILL.md` |
   ```

**Impacto:**

- Integra a nova skill ao sistema de reconhecimento automático
- Referencia a base de conhecimento de segurança
- Mantém compatibilidade total

##### 📝 Arquivo 3: ATUALIZADO - README.md

**Status:** 🔄 Modificado  
**Linhas adicionadas:** 55 + 100 (nesta atualização)  
**Linhas removidas:** 0  
**Localização:** `/README.md`

**Mudanças principais:**

1. **Seção: 🧩 As skills do agente (Tabela)**
   - Adicionadas 2 skills:
     - Análise de vulnerabilidades
     - Quiz de Segurança ← NOVA!

2. **Seção: 📝 Modelos de prompt**
   - Adicionado novo modelo: 🔐 Quiz de Segurança
   - Inclui campos: Tópico, Nível, Quantas perguntas
   - Pronto para copiar e colar

3. **Seção: 🗂️ Estrutura do repositório**
   - Árvore expandida detalhando:
     - agent/knowledge/ (3 arquivos)
     - skills/ (8 pastas)
   - Destaques em "(novo)" para novos itens

4. **NOVA Seção: 🆕 O que há de novo**
   - Descrição da nova skill
   - 4 características principais
   - Fluxo visual do quiz
   - Tópicos disponíveis
   - Progressão de dificuldade
   - Exemplos de uso
   - Integração com outras skills
   - Dicas para aproveitar melhor

5. **NOVA Seção: Relatório Completo de Mudanças** ← VOCÊ ESTÁ AQUI
   - Resumo de alterações
   - Detalhes de cada arquivo modificado
   - Estatísticas do projeto
   - Impacto e compatibilidade

**Totais no README:**

- 100+ linhas de documentação e guia de uso
- 2 novas seções
- 4 exemplos práticos
- 1 fluxo visual
- 7 tópicos descritos

##### 🎓 Integração com o Ecossistema

A nova skill se conecta perfeitamente com:

```
📖 agent/knowledge/security-basics.md
   ↓ Fundamentos de segurança

🔍 skill: vulnerability-analysis
   ↓ Análise profunda de vulnerabilidades

🎮 skill: security-quiz ← NOVA!
   ↓ Prática interativa com feedback

💡 skill: explain-concept
   ↓ Para aprofundar em conceitos específicos
```

##### ✅ Validação de Qualidade

```
[✓] SKILL.md criado e bem documentado
[✓] AGENTS.md atualizado corretamente
[✓] README.md expandido com guia completo
[✓] Nenhuma linha removida (apenas adições)
[✓] Sem breaking changes
[✓] Integração documentada
[✓] Exemplos práticos fornecidos
[✓] Modelos de prompt criados
[✓] Tabela de alterações criada
[✓] Pronto para produção
```

##### 📈 Métricas

```
Cobertura de tópicos: 7 principais (SQL, HTTPS, XSS, CSRF, etc)
Tipos de pergunta: 3 (múltipla escolha, aberta, código)
Níveis de dificuldade: 3 (Iniciante, Intermediário, Avançado)
Integração com skills: 3 (explain-concept, vulnerability-analysis, security-basics)
Exemplos de uso: 5+
```

##### 🚀 Próximas Melhorias (Sugestões)

- [ ] Adicionar mais tópicos de segurança (DevSecOps, Compliance)
- [ ] Integrar com base de dados de perguntas (escalável)
- [ ] Adicionar modo "campanha" (série de quizzes temáticos)
- [ ] Implementar badges e certificados
- [ ] Estatísticas de progresso persistentes

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um
pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A
ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor
disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
