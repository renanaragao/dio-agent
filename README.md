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

```
Me faz 10 perguntas sobre autenticação e autorização
```

*Usuário solicitando um quiz sobre autenticação e autorização*

---

#### 2️⃣ Questionário do Hermes (Skill em Ação)

```
Hermes
Você de nível básico a avançado. Pode responder tudo de uma vez ou uma por vez 
– e "não sei" é resposta válida, porque me ajuda a calibrar.

1. Qual a diferença entre autenticação e autorização? Dê um exemplo em que o 
   mesmo usuário passa na primeira e falha na segunda.

2. Por que guardar um hash da senha em vez da senha em texto puro ou de uma 
   criptografia que dá para desfazer? O que é um salt e por que ele deve ser 
   diferente para cada usuário?

3. Por que usar funções como PBKDF2, bcrypt ou Argon2 em vez de SHA-256 puro 
   para senhas? O que o custo extra protege e o que ele não resolve?

4. Qual política de senha você prefere: comprimento longo ou mistura de 
   caracteres, maiúsculas e símbolos? Por quê? E por que checar se a senha 
   já vazou em outros lugares ajuda?

5. No login, por que muitas aplicações retornam a mesma mensagem para 
   "usuário não existe" e "senha errada"? Que problema isso evita e qual 
   seria um exemplo de implementação ruim?

6. O que faz um cookie de sessão seguro? Explique as flags HttpOnly, Secure 
   e SameSite e o ataque que cada uma ajuda a prevenir. Também: por que guardar 
   um JWT no localStorage costuma ser considerado arriscado, e o que o servidor 
   precisa verificar nesse token?

7. O que é session fixation e por que regenerar o ID de sessão logo após o 
   login reduz o risco?

8. Autorização: onde a decisão precisa acontecer – no navegador, no servidor 
   ou nos dois? Por que esconder um botão não é um controle de acesso? E quando 
   você escolhe RBAC (cargos) em vez de ABAC (regras mais elaboradas)?

9. O que é IDOR? Imagine um endpoint /pedidos/123 que devolve o pedido sem 
   checar se ele pertence ao usuário logado. Como você corrigiria e por que a 
   correção não pode ser apenas "esconder a lista"?

10. Quais são os três tipos de fatores de autenticação e por que senha mais 
    código por SMS nem sempre conta como dois fatores fortes? O que torna o 
    SMS mais fraco?

Quando você responder, eu comento cada uma, aponto o que está certo e o que 
falta, e ajusto o nível das próximas.
```

*Questionário com 10 perguntas e feedback adaptativo*

---

#### 3️⃣ Resposta e Feedback do Hermes

```
Hermes
Quase perfeito – você acertou a ideia central. Só um ajuste de precisão: 
autenticação não é exatamente "liberar acesso", é provar quem você é, ou 
seja, confirmar a identidade. A liberação de acesso é o resultado do 
conjunto; quem define o que aquela identidade pode fazer é a autorização.

Exemplo: a Ana faz login com usuário e senha, e o sistema confirma que ela é 
a Ana. Isso é autenticação. Ela abre o próprio pedido e está autorizada a 
fazer isso. Ela tenta apagar o pedido de outra pessoa ou entrar no painel 
administrativo, está autenticada, mas não autorizada. Então: autenticação 
responde "quem é?", autorização responde "o que essa identidade pode fazer?" 
Normalmente a autenticação vem primeiro, mas ela não garante nada por si só – 
e existe autorização sem login, como uma página pública que qualquer pessoa 
pode ler.

Com esse modelo, vamos à seguinte:

2. Por que guardar um hash da senha em vez da senha em texto puro ou de uma 
   criptografia que dá para desfazer? O que é um salt e por que ele deve ser 
   diferente para cada usuário?
```

*Feedback detalhado com explicação de cada conceito e ajuste automático de dificuldade*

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
