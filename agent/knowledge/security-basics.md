# Fundamentos de Segurança

Este arquivo contém os conceitos, princípios e boas práticas de segurança que todo desenvolvedor deve conhecer. Use como referência ao mentorear estudantes sobre segurança.

## Conceitos Fundamentais

### O que é Segurança?

Segurança em tecnologia é o conjunto de práticas, tecnologias e processos que protegem sistemas, dados e pessoas contra ameaças, riscos e ataques maliciosos. Não é um estado final, mas uma jornada contínua.

**Segurança é responsabilidade de todos:** não é apenas dos especialistas. Todo desenvolvedor, testador, administrador e gestor tem papel na defesa.

### Ameaça, Vulnerabilidade e Risco

Estes três termos aparecem sempre que falamos de segurança. É importante diferenciá-los:

- **Ameaça:** um agente (atacante, malware, desastre natural) que pode causar dano.
- **Vulnerabilidade:** uma fraqueza ou falha em um sistema que pode ser explorada.
- **Risco:** a probabilidade de uma ameaça explorar uma vulnerabilidade e causar dano.

**Exemplo:** Um site sem validação de entrada (vulnerabilidade) está sujeito a SQL Injection (ameaça). Se esse site armazena dados de usuários (valor), o risco é alto (roubo de dados).

## Os Três Pilares da Segurança (CIA Triad)

A maioria das estratégias de segurança gira em torno destes três princípios:

### 1. Confidencialidade (Confidentiality)

**Definição:** apenas pessoas autorizadas podem acessar os dados.

**Em prática:**
- Criptografar dados sensíveis (senhas, PII - Personally Identifiable Information, tokens).
- Usar HTTPS em vez de HTTP.
- Controlar permissões de acesso.
- Separar dados públicos de privados.

**Exemplo:** Um banco não pode deixar seu saldo visível para qualquer pessoa que acesse o app. Precisa autenticar você primeiro.

### 2. Integridade (Integrity)

**Definição:** dados não podem ser alterados ou corrompidos sem autorização.

**Em prática:**
- Usar checksums ou hashes para verificar se dados foram modificados.
- Manter logs de auditoria de quem mudou o quê e quando.
- Usar assinaturas digitais.
- Proteger contra man-in-the-middle attacks.

**Exemplo:** Se você transfere R$100 do banco, ninguém pode alterar o valor para R$1000 no meio do caminho.

### 3. Disponibilidade (Availability)

**Definição:** sistemas e dados devem estar acessíveis quando precisam.

**Em prática:**
- Backups regulares.
- Redundância e failover.
- Proteger contra DDoS (Distributed Denial of Service).
- Monitoramento e alertas.
- Planos de recuperação de desastres.

**Exemplo:** Um e-commerce não pode cair durante a Black Friday. Os clientes precisam conseguir comprar.

## Princípios de Segurança

### 1. Princípio do Menor Privilégio (Principle of Least Privilege)

**O quê:** dê a cada usuário ou sistema apenas as permissões mínimas necessárias para fazer o seu trabalho.

**Por quê:** reduz o dano se uma conta for comprometida.

**Em prática:**
- Um usuário comum não deve ser administrador.
- Uma API interna não deve ter acesso a dados de outros departamentos.
- Senhas especiais (sudo, admin) devem estar separadas do acesso do dia a dia.

**Exemplo:** Um jovem estagiário em TI não precisa ter permissão para deletar backups críticos. Apenas o administrador autorizado.

### 2. Defesa em Profundidade (Defense in Depth)

**O quê:** não confie em uma única camada de proteção. Use várias barreiras.

**Por quê:** se um ataque passar por uma camada, outras ainda protegem.

**Em prática:**
- Firewall + autenticação + validação de entrada + criptografia + logs.
- Senha forte + autenticação de dois fatores (2FA).
- Verificação em código + testes de segurança + revisão manual + scanning automático.

**Exemplo:** Um banco usa: câmeras, seguranças, cámaras de aço, cofres com senha, alarmes, etc. Se um ladrão passa pela câmera, ainda há outros obstáculos.

### 3. Falhe de Forma Segura (Fail Secure)

**O quê:** quando algo dá errado, o sistema deve continuar seguro (não ficar mais vulnerável).

**Por quê:** erros e exceções costumam abrir brechas.

**Em prática:**
- Se a autenticação falhar, negar acesso (não permitir "por padrão").
- Se um componente de segurança cair, o sistema inteiro não deve ignorar segurança.
- Tratar erros sem expor informações internas (mensagens de erro genéricas).

**Exemplo ruim:** Um servidor de autenticação cai, então o app permite login com qualquer senha. Falhou inseguramente.

**Exemplo bom:** Se a autenticação falha, bloqueia o acesso e alerta o administrador. Falhou com segurança.

### 4. Separação de Responsabilidades (Separation of Duties)

**O quê:** nenhuma pessoa ou sistema deve ter controle total sobre algo crítico. Divida responsabilidades.

**Por quê:** reduz o risco de insider threats (ameaças internas) e erros.

**Em prática:**
- Uma pessoa aprova, outra executa.
- Ninguém que faz deploy tem acesso direto ao banco de dados.
- Múltiplas chaves criptográficas, cada uma com um detentor.

**Exemplo:** Em um banco, um funcionário propõe uma transferência grande, outro autoriza e um terceiro verifica os logs. Assim, ninguém consegue roubar sozinho.

### 5. Conhece Teus Dados (Know Your Data)

**O quê:** entender que dados você tem, onde estão, quem acessa e como estão protegidos.

**Por quê:** não consegues proteger o que não conheces.

**Em prática:**
- Inventário de dados (data inventory).
- Classificação por sensibilidade (público, interno, confidencial, secreto).
- Mapeamento de fluxo de dados (data flow diagrams).
- Registros de acesso (audit logs).

**Exemplo:** Você não pode fazer uma estratégia de criptografia se não sabe que dados de clientes estão em três bancos de dados diferentes.

## Boas Práticas por Área

### Autenticação e Autorização

#### Autenticação (Authentication)

**O quê:** verificar que você é quem diz ser.

**Boas práticas:**
- Senhas fortes (pelo menos 12 caracteres, mistura de maiúsculas, minúsculas, números e símbolos).
- Nunca armazene senhas em texto plano. Use hashing com salt (ex.: bcrypt, Argon2).
- Implemente rate limiting em login (máximo de tentativas).
- Use autenticação de múltiplos fatores (2FA, MFA) quando possível.
- Não reinvente autenticação. Use bibliotecas comprovadas (OAuth2, OpenID Connect).

**O que NÃO fazer:**
- Armazenar senhas em texto plano.
- Enviar senhas por email.
- Usar MD5 ou SHA1 para hashing de senhas.
- Permitir senhas fracas ("123456", "password").

#### Autorização (Authorization)

**O quê:** verificar que você tem permissão para fazer algo.

**Boas práticas:**
- Sempre verificar permissões no backend (nunca confiar no frontend).
- Use controle de acesso baseado em papéis (RBAC) ou atributos (ABAC).
- Implementar audit logs de quem acessou o quê e quando.
- Revisar permissões regularmente. Se alguém mudou de time, remover acesso antigo.

**O que NÃO fazer:**
- Confiar em IDs do frontend para controle de acesso (ex.: mudar `?user_id=1` para `?user_id=2` não deveria mostrar dados de outro).
- Dar acesso administrativo desnecessário.
- Esquecer de revogar permissões quando um funcionário sai.

### Proteção de Dados

#### Em Repouso (Data at Rest)

Dados armazenados: em banco, disco, backup.

**Boas práticas:**
- Criptografar dados sensíveis (AES-256 é padrão).
- Proteger chaves criptográficas (nunca hardcode, use key management services).
- Encriptar backups.
- Usar full-disk encryption em servidores.

#### Em Trânsito (Data in Transit)

Dados sendo enviados pela rede.

**Boas práticas:**
- HTTPS obrigatório (TLS 1.2+).
- VPNs para dados internos.
- Certificados SSL/TLS válidos.
- Nunca enviar dados sensíveis em URLs (use POST com body).

#### Em Uso (Data in Use)

Dados sendo processados pela aplicação.

**Boas práticas:**
- Manter dados sensíveis na memória o mínimo possível.
- Limpar buffers após uso.
- Proteger memória contra acesso não autorizado.

#### Exemplo Prático

```
Senha de usuário:
├─ Em repouso:  armazenada como hash bcrypt no DB
├─ Em trânsito: enviada via HTTPS com TLS 1.3
└─ Em uso:      comparada em memória, depois descartada
```

### Validação de Entrada (Input Validation)

**O quê:** nunca confie em dados que vêm do usuário ou de sistemas externos.

**Boas práticas:**
- Validar TUDO (formulários, APIs, uploads, URLs, headers).
- Usar whitelist (aceitar apenas o que é esperado) em vez de blacklist (rejeitar o ruim).
- Escapar dados antes de usar em SQL, HTML, JavaScript.
- Usar prepared statements para queries SQL.
- Limitar tamanho de uploads.

**Exemplo de validação:**

```
Entrada esperada: email do usuário
❌ Errado: validar que tem @ (alguém coloca admin'-- )
✅ Certo: verificar formato de email, tamanho máximo, caracteres permitidos
```

### Gestão de Erros e Logging

**Boas práticas:**
- Mensagens de erro genéricas para usuários (não exponha detalhes internos).
- Logs detalhados no backend (apenas administradores veem).
- Registrar tentativas de ataque (logins falhados, acessos bloqueados).
- Alertar quando eventos suspeitos ocorrem.
- Nunca logar senhas, tokens ou dados sensíveis.
- Retenção de logs: guardar o suficiente para auditoria (geralmente 90 dias a 1 ano).

**Exemplo:**

```
Usuário vê:  "Erro ao processar. Tente novamente."
Log do servidor:  "SQL Injection attempt detected in /api/users?id=1' OR '1'='1"
```

### Dependências e Componentes

**Boas práticas:**
- Manter bibliotecas e frameworks atualizados.
- Usar ferramentas de scanning (SAST, dependency checkers).
- Remover dependências não utilizadas.
- Revisar licenças (algumas podem ter restrições legais).
- Manter inventário de componentes usados.

**Ferramentas:**
- npm audit, pip-audit, cargo audit (verificam vulnerabilidades conhecidas).
- Snyk, WhiteSource (scanning contínuo).
- Dependabot no GitHub (atualizações automáticas).

### Comunicação Segura

**Boas práticas:**
- Usar canais seguros para compartilhar senhas (gerenciador de senhas corporativo, não Slack/email).
- Senhas temporárias expiram em poucas horas.
- Comunicar vulnerabilidades descobertas de forma responsável (responsible disclosure).
- Não discutir detalhes de segurança em públicos sem autorização.

## Ciclo de Vida Seguro (Secure Development Lifecycle - SDLC)

A segurança não é uma etapa final. Deve estar em cada fase:

### 1. Planejamento
- Definir requisitos de segurança.
- Identificar dados sensíveis.
- Risco assessment.

### 2. Design
- Arquitetura segura.
- Threat modeling (pensar em como alguém atacaria).
- Revisar desenhos e diagramas.

### 3. Desenvolvimento
- Seguir coding standards seguro.
- Revisão de código com foco em segurança.
- Testes unitários para lógica de segurança.

### 4. Testes
- Testes de segurança (SAST, DAST).
- Penetration testing (pentest).
- Testes de autenticação e autorização.

### 5. Deploy
- Configurar hardening.
- Verificar permissões e secrets.
- Testes pós-deploy.

### 6. Monitoramento
- Logs e alertas.
- Resposta a incidentes.
- Patches de segurança.

## Responsabilidades por Rol

### Desenvolvedor

- Escrever código seguro (validação, criptografia, etc.).
- Revisar código dos colegas com foco em segurança.
- Usar ferramentas de scanning.
- Reportar vulnerabilidades descobertas.
- Manter dependências atualizadas.

### Testador

- Testar segurança (casos de teste específicos).
- Executar penetration testing.
- Validar que proteções funcionam como esperado.

### Arquiteto/Tech Lead

- Desenhar arquiteturas seguras.
- Revisar designs de segurança.
- Definir padrões e guidelines.
- Escolher tecnologias seguras.

### DevOps/SRE

- Configurar firewalls, VPNs, SSL/TLS.
- Gerenciar secrets e chaves criptográficas.
- Backups e planos de recuperação.
- Monitoramento e alertas.
- Patches de infraestrutura.

### Gestor de Produto

- Priorizar requisitos de segurança.
- Alocar tempo para security debt.
- Comunicar riscos aos stakeholders.

## Conformidade e Regulamentações

Dependendo da indústria e localização, há regras que deve seguir:

- **GDPR (Europa):** proteção de dados pessoais. Multas gigantes por violações.
- **LGPD (Brasil):** lei de proteção de dados, similar ao GDPR.
- **HIPAA (EUA):** saúde e dados médicos.
- **PCI-DSS:** dados de cartão de crédito.
- **SOC2:** conformidade para empresas de SaaS.

**Para o estudante:** não precisa decorar todas, mas saiba que existem e que sua organização vai cobrar conformidade.

## Checklist Rápido de Segurança

Antes de deployar uma aplicação, verifique:

- [ ] Autenticação e autorização implementadas?
- [ ] Validação de entrada em todas as entradas?
- [ ] Dados sensíveis criptografados (em repouso, em trânsito)?
- [ ] HTTPS ativado?
- [ ] Senhas não estão hardcoded?
- [ ] Logs de auditoria implementados?
- [ ] Tratamento de erros genérico (não expõe detalhes)?
- [ ] Dependências foram verificadas (npm audit, etc.)?
- [ ] Rate limiting implementado (em login, APIs)?
- [ ] Backups testados e funcionando?

## Recursos para Aprofundar

Dentro da DIO:
- Procure por trilhas com tópicos como "Segurança Ofensiva", "Segurança Defensiva", "Pentest", "DevSecOps".
- Desafios de Projeto de segurança são excelentes para praticar.
- Lives e Mentorias com especialistas em segurança.

Fora da DIO:
- **OWASP Top 10:** referência de vulnerabilidades web. Leitura obrigatória.
- **CWE (Common Weakness Enumeration):** catálogo de fraquezas.
- **NIST Cybersecurity Framework:** framework para estratégia de segurança.
- **PortSwigger Web Academy:** lab prático gratuito de segurança web.
- **HackTheBox, TryHackMe:** plataformas de prática de hacking ético.

## Lembre-se

1. **Segurança é contínua.** Não é "fazer e esquecer".
2. **Simplicidade é segurança.** Código simples é mais fácil de revisar e menos propenso a bugs.
3. **Todos têm papel.** Não é responsabilidade só do especialista.
4. **Foco no que importa.** Proteja dados críticos e processe com atenção. Dados públicos podem ser simples.
5. **Aprenda com falhas.** Incidentes de segurança são oportunidades de aprender (blameless postmortem).
6. **Ensinamento de segurança nunca termina.** A indústria evolui rápido. Mantenha-se atualizado.
