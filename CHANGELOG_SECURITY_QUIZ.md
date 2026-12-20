# 📋 Resumo de Alterações - Skill: Quiz de Segurança

## 🎯 Objetivo
Criação de uma nova skill interativa para praticar segurança com quizzes adaptativos que ajustam a dificuldade conforme o desempenho do estudante.

---

## 📝 Arquivos Alterados

### ✨ **1. Novo arquivo: `skills/security-quiz/SKILL.md`**

**Tipo:** Criação  
**Status:** ✅ Novo

**Conteúdo:**
- Guia completo da skill "Quiz de Segurança"
- Processo detalhado com 8 etapas de execução
- Escala de níveis (Iniciante, Intermediário, Avançado)
- Fluxo do quiz com estrutura de feedback
- Progressão automática de dificuldade
- Tópicos sugeridos com exemplos (SQL Injection, HTTPS, Brute Force, Autenticação, XSS, CSRF, Proteção de Dados, etc.)
- Tipos de perguntas (múltipla escolha, aberta, análise de código)
- Referências a materiais de apoio e outras skills

**Exemplo de uso:**
```
Quero fazer um quiz sobre SQL Injection para praticar.
```

---

### 🔄 **2. Atualizado: `AGENTS.md`**

**Tipo:** Atualização  
**Status:** ✅ Modificado

**Mudanças:**
1. **Seção "Base de conhecimento"**
   - Adicionada referência a `agent/knowledge/security-basics.md`

2. **Tabela de Skills**
   - Adicionada nova linha na tabela de skills:
   ```
   | Quiz de Segurança | quer praticar e consolidar conhecimento em segurança com perguntas interativas e feedback adaptado | `skills/security-quiz/SKILL.md` |
   ```

**Linhas adicionadas:** 2 (1 referência + 1 skill)

---

### 🔄 **3. Atualizado: `README.md`**

**Tipo:** Atualização  
**Status:** ✅ Modificado

**Mudanças:**

1. **Seção "🧩 As skills do agente"**
   - Adicionadas 2 novas linhas à tabela:
     - Análise de vulnerabilidades
     - Quiz de Segurança (com descrição e exemplo)

2. **Seção "📝 Modelos de prompt"**
   - Adicionado novo modelo de prompt: **🔐 Quiz de Segurança**
   ```
   Quero fazer um quiz sobre segurança para praticar.
   - Tópico: [ex: SQL Injection, HTTPS, Brute Force, Autenticação, XSS, CSRF]
   - Nível: [ex: Iniciante, Intermediário, Avançado - ou deixar o agente descobrir]
   - Quantas perguntas: [ex: 5, 10 - ou deixar o padrão]
   ```

3. **Seção "🗂️ Estrutura do repositório"**
   - Expandida a árvore de diretórios para incluir:
     - `agent/knowledge/security-basics.md` (Fundamentos de segurança - novo)
     - `skills/security-quiz/` (Quiz interativo de segurança - novo)

4. **Nova seção: "🆕 O que há de novo"**
   - Descrição detalhada da nova skill
   - Características principais
   - Como usar
   - Exemplo de prompt

5. **Nova seção: "📝 Arquivos alterados na última atualização"**
   - Tabela mostrando os 3 arquivos alterados com tipo, status e descrição

**Linhas adicionadas:** 55 (completamente reformatado com novas seções)

---

## 📊 Resumo de Mudanças

```
Total de arquivos alterados: 3
├── ✨ Novos: 1 (skills/security-quiz/SKILL.md)
└── 🔄 Atualizados: 2 (AGENTS.md, README.md)

Total de linhas adicionadas: ~60
Total de linhas removidas: 0 (apenas adições)
```

---

## 🚀 Como a nova skill funciona

### Fluxo do Usuário:

1. **Iniciar Quiz**
   ```
   Usuário: "Quero fazer um quiz sobre SQL Injection"
   ```

2. **Primeira Pergunta (Nível: Iniciante)**
   - Agente apresenta pergunta simples
   - Usuário responde

3. **Feedback Imediato**
   ```
   ✅ Correto! Explicação de por que está certo...
   ou
   ❌ Errado. A resposta certa é... Aqui está o porquê...
   ```

4. **Progressão Automática**
   - 2 acertos seguidos → próximo nível
   - 1 erro → mantém nível ou volta
   - 2 erros → volta um nível

5. **Encerramento**
   - Resumo: acertos, erros, nível final
   - Sugestão de próximos passos

---

## 🔗 Integração com outras Skills

A nova skill conecta com:

- **`vulnerability-analysis`** - Para aprofundar em conceitos específicos
- **`explain-concept`** - Para revisão detalhada de tópicos
- **`security-basics.md`** - Base de conhecimento em segurança

---

## ✅ Checklist de Implementação

- [x] Criar `skills/security-quiz/SKILL.md` com guia completo
- [x] Atualizar tabela de skills em `AGENTS.md`
- [x] Adicionar referência a `security-basics.md` em `AGENTS.md`
- [x] Atualizar seção de skills em `README.md`
- [x] Adicionar modelo de prompt em `README.md`
- [x] Expandir estrutura de diretórios em `README.md`
- [x] Criar seção "O que há de novo" em `README.md`
- [x] Criar tabela de arquivos alterados em `README.md`

---

## 📚 Referência Completa

**Skill:** Quiz de Segurança  
**Localização:** `skills/security-quiz/SKILL.md`  
**Trigger:** Quando o estudante quer praticar segurança com quizzes  
**Níveis:** Iniciante → Intermediário → Avançado  
**Tópicos:** SQL Injection, HTTPS, Brute Force, Autenticação, XSS, CSRF, Criptografia, e mais
