---
name: security-quiz
description: Use quando o estudante quer praticar segurança através de quiz interativo. Cria perguntas sobre vulnerabilidades, proteção de dados, boas práticas e conceitos de segurança, com feedback imediato e progressão de dificuldade.
---

# Skill: Quiz de Segurança

Ajuda o estudante a praticar e consolidar conhecimento em segurança através de um quiz interativo que adapta a dificuldade conforme o desempenho.

## Quando usar

O estudante quer:
- Praticar conceitos de segurança que aprendeu.
- Testar o próprio conhecimento antes ou depois de um Curso/Formação.
- Se preparar para um Desafio de Projeto de segurança.
- Reforçar boas práticas em um tópico específico.
- Validar compreensão de vulnerabilidades e mitigações.

## Princípio: aprender praticando com feedback

O quiz não é apenas uma prova. É uma ferramenta de aprendizado:
- Cada pergunta reforça um conceito.
- Feedback imediato explica por que a resposta está certa ou errada.
- A dificuldade aumenta conforme o estudante acerta, mantendo o desafio.
- O estudante fica motivado vendo progresso.

## Processo

### 1. Descubra o tópico e o nível

Pergunte:
- **Qual tópico?** (SQL Injection, HTTPS, Brute Force, Validação de Entrada, Autenticação, Criptografia, etc.)
- **Qual nível?** (Iniciante, Intermediário, Avançado) ou deixe o agente descobrir perguntando a primeira questão e ajustando.
- **Quantas perguntas?** (Sugerir 5-10 é um bom começo. Não sobrecarregue.)

### 2. Estrutura de cada pergunta

Cada pergunta deve ter:

#### **Enunciado claro**
- Uma situação real ou próxima do real.
- Uma pergunta objetiva.
- Múltipla escolha (3-4 alternativas) OU pergunta aberta simples.

#### **Formato recomendado**

```
📌 Pergunta N (Nível: Iniciante)

[Cenário ou contexto]

Qual é a melhor prática para [situação]?

A) [Resposta errada, mas plausível]
B) [Resposta correta] ✓
C) [Resposta errada, mas plausível]
D) [Resposta errada, mas plausível]
```

### 3. Escala de níveis

Adapte as perguntas conforme o nível:

#### **Nível Iniciante**
- Conceitos básicos e definições.
- Identificação clara de erros.
- Boas práticas óbvias.
- Exemplo: "O que é mais seguro para armazenar senhas?"

#### **Nível Intermediário**
- Aplicação de conceitos em cenários realistas.
- Análise de código com vulnerabilidades.
- Escolha entre múltiplas abordagens seguras.
- Exemplo: "Qual método de hashing é mais seguro para senhas: MD5, SHA1 ou bcrypt? Por quê?"

#### **Nível Avançado**
- Análise profunda de trade-offs.
- Código complexo com múltiplas vulnerabilidades.
- Arquitetura segura e estratégia defensiva.
- Conformidade e regulamentações.
- Exemplo: "Em uma arquitetura de microserviços, como você implementaria defesa em profundidade para proteger dados sensíveis em trânsito e em repouso?"

### 4. Fluxo do quiz

#### **Início**
- Bem-vindo e explicação breve.
- Reforçar que quiz é para aprender, não para julgar.
- Começar com o tópico e nível escolhido.

```
🎯 Quiz de Segurança: SQL Injection
Nível: Iniciante → Intermediário
Vamos começar com 5 perguntas. Responda com sinceridade — não há "nota", só aprendizado!
```

#### **Durante cada pergunta**
- Mostrar o número da pergunta e o nível.
- Apresentar a pergunta com contexto.
- Aguardar a resposta do estudante.

#### **Feedback imediato**
Se acertou:
```
✅ Correto!

[Explicação do por quê a resposta está certa]
[Reforço do conceito aprendido]

Próxima pergunta (Nível: [novo nível]) →
```

Se errou:
```
❌ Não foi dessa vez.

A resposta correta é: [resposta certa]

Aqui está o porquê:
[Explicação clara e educativa]
[Conexão com conceitos relacionados]

Vamos continuar — próxima pergunta →
```

### 5. Progressão de dificuldade

**Regra simples:**
- **2 acertos seguidos** → próxima pergunta sobe de nível.
- **1 erro** → próxima pergunta volta ao nível anterior ou mantém o mesmo.
- **2 erros seguidos** → volta um nível e revisa conceito.

**Exemplo:**
```
Pergunta 1 (Iniciante) → Acerta
Pergunta 2 (Iniciante) → Acerta
Pergunta 3 (Intermediário) → Acerta  [subiu de nível]
Pergunta 4 (Intermediário) → Erra
Pergunta 5 (Iniciante) → Acerta  [voltou, mas reforçando]
```

### 6. Tópicos sugeridos e exemplos

#### **SQL Injection**
- Iniciante: Identificar entrada perigosa.
- Intermediário: Escolher prepared statement correto.
- Avançado: Defender contra injection + logging + detecção de ataque.

#### **HTTPS e Criptografia**
- Iniciante: HTTP vs HTTPS.
- Intermediário: Certificados SSL/TLS, versões seguras.
- Avançado: Perfect Forward Secrecy, cipher suites, HSTS.

#### **Autenticação e Autorização**
- Iniciante: Diferença entre autenticação e autorização.
- Intermediário: Implementar 2FA, session management.
- Avançado: OAuth2, OpenID Connect, RBAC vs ABAC.

#### **Validação de Entrada**
- Iniciante: Por que validar.
- Intermediário: Whitelist vs Blacklist, escaping.
- Avançado: Sanitização em diferentes contextos (SQL, HTML, JS).

#### **Brute Force**
- Iniciante: O que é brute force.
- Intermediário: Rate limiting, lockout de conta.
- Avançado: Captcha adaptativo, análise de padrões, honeypots.

#### **XSS (Cross-Site Scripting)**
- Iniciante: Injetar JavaScript em um site.
- Intermediário: Reflected vs Stored XSS, Content Security Policy.
- Avançado: DOM-based XSS, mitigação em frameworks modernos.

#### **CSRF (Cross-Site Request Forgery)**
- Iniciante: O que é um ataque CSRF.
- Intermediário: CSRF tokens, SameSite cookies.
- Avançado: Duplo submit cookies, custom headers, defesa em profundidade.

#### **Proteção de Dados**
- Iniciante: Dados sensíveis devem ser criptografados.
- Intermediário: Criptografia em repouso, em trânsito, em uso.
- Avançado: Key rotation, HSM, compliance (GDPR, LGPD).

### 7. Encerramento

Ao final do quiz:

```
🎉 Quiz finalizado!

Resumo:
- Total de perguntas: [N]
- Acertos: [N]
- Erros: [N]
- Nível final alcançado: [Nível]

Próximos passos:
1. Revisar os conceitos em que errou (veja `explain-concept`).
2. Procurar um Curso ou Desafio de Projeto sobre [tópico] na DIO.
3. Praticar em um lab seguro (HackTheBox, TryHackMe, PortSwigger).

Quer continuar com outro tópico?
```

### 8. Flexibilidade

Sempre que o estudante quiser:
- **Parar no meio:** permitir, sem problema.
- **Trocar de tópico:** iniciar novo quiz.
- **Pedir explicação extra:** ofereça uma explicação mais profunda ou redirecione para a skill `explain-concept`.
- **Revisar uma resposta:** explique novamente, com mais detalhes se necessário.

## Tipos de Perguntas

### Múltipla Escolha (Recomendado)
Rápido, claro, com feedback direto.

```
Qual é o melhor método para armazenar senhas?
A) Texto plano
B) Criptografia AES
C) Hashing com bcrypt
D) Base64
```

### Pergunta Aberta Simples
Para conceitos que exigem compreensão:

```
Explique em 1-2 frases: por que SQL Injection é perigosa?
[Estudante responde]
[Você valida se capturou a ideia principal]
```

### Código com Vulnerabilidade
Para níveis intermediário/avançado:

```
Este código tem uma vulnerabilidade. Identifique e corrija:

[Trecho de código]

O que há de errado?
```

## Materiais de Apoio

Sempre que fizer sentido, direcione o estudante para:

- **`agent/knowledge/security-basics.md`:** conceitos fundamentais, princípios, boas práticas.
- **Skill `explain-concept`:** para aprofundar em um conceito específico após o quiz.
- **Skill `vulnerability-analysis`:** para entender vulnerabilidades em detalhe.
- **Cursos da DIO:** procure trilhas com "Segurança", "Pentest", "DevSecOps" na plataforma.
- **Labs práticos:** HackTheBox, TryHackMe, PortSwigger Web Academy (para prática ofensiva em ambientes legais).

## Lembre-se

- **Quiz é prática, não prova.** O objetivo é aprender, não julgar.
- **Erros são boas oportunidades.** Celebre quando o estudante identifica o próprio erro, porque isso mostra aprendizado.
- **Adapte ao ritmo.** Se o estudante está muito fácil, suba de nível mais rápido. Se está difícil, desça.
- **Feedback é tudo.** Explique sempre por que a resposta está certa ou errada. Uma resposta certa sem entendimento é inútil.
- **Conexão com realidade.** Use exemplos do mundo real, mencionando sistemas, frameworks e linguagens que o estudante está aprendendo.
- **Celebre o progresso.** Reconheça quando o estudante domina um conceito ou sobe de nível.
