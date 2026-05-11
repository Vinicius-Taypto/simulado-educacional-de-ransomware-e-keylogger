# 🛡️ Estratégias de Defesa contra Malwares

> Documentação complementar ao projeto de simulação educacional de malwares.

---

## 1. Defesa em Profundidade (Defense in Depth)

A abordagem mais eficaz em cibersegurança não é uma solução única, mas **múltiplas camadas de controle** — de forma que, se uma falha, as outras ainda protegem.

```
┌─────────────────────────────────────────────────────────┐
│   CAMADA 7 — CONSCIENTIZAÇÃO E TREINAMENTO DO USUÁRIO   │
├─────────────────────────────────────────────────────────┤
│   CAMADA 6 — POLÍTICAS DE SEGURANÇA E GOVERNANÇA        │
├─────────────────────────────────────────────────────────┤
│   CAMADA 5 — SEGURANÇA DE ENDPOINT (Antivírus / EDR)    │
├─────────────────────────────────────────────────────────┤
│   CAMADA 4 — FIREWALL & SISTEMA DE DETECÇÃO (IDS/IPS)  │
├─────────────────────────────────────────────────────────┤
│   CAMADA 3 — SANDBOXING E VIRTUALIZAÇÃO                 │
├─────────────────────────────────────────────────────────┤
│   CAMADA 2 — AUTENTICAÇÃO FORTE (MFA / Zero Trust)      │
├─────────────────────────────────────────────────────────┤
│   CAMADA 1 — BACKUP E RECUPERAÇÃO DE DESASTRES          │
└─────────────────────────────────────────────────────────┘
```

---

## 2. Defesa contra Ransomware

### 2.1. Estratégia de Backup — Regra 3-2-1

A **regra 3-2-1** é considerada o padrão-ouro para proteção de dados:

| Número | Significado |
|--------|-------------|
| **3** | Manter 3 cópias dos dados |
| **2** | Armazenar em 2 mídias diferentes (HD interno + nuvem, HD interno + fita) |
| **1** | Manter 1 cópia **offsite** (fora do local físico) |

> **Por que isso derrota o ransomware?** Porque mesmo que o atacante criptografe todos os arquivos locais e backups conectados à rede, a cópia offsite permanece intacta.

**Variante moderna — Regra 3-2-1-1-0:**
- +1 cópia **imutável** (write-once, não pode ser modificada nem excluída)
- +0 erros verificados nos backups (teste regularmente a restauração)

### 2.2. Controles Técnicos

**Princípio do Menor Privilégio (PoLP):**
- Usuários comuns não devem ter direitos de administrador
- Um ransomware executado com privilégios limitados só cifra os arquivos acessíveis àquele usuário
- Implante controle de acesso baseado em papéis (RBAC)

**Software atualizado:**
- O WannaCry (2017) explorou a vulnerabilidade **EternalBlue** no SMBv1 do Windows
- A Microsoft havia lançado o patch (MS17-010) **dois meses antes** do ataque
- Sistemas não atualizados foram devastados; sistemas com patch, protegidos

**Soluções EDR (Endpoint Detection and Response):**
- Diferente do antivírus tradicional (baseado em assinaturas), o EDR analisa **comportamento**
- Detecta: "este processo está abrindo e modificando 1.000 arquivos em 30 segundos" → comportamento de ransomware → bloqueia e alerta
- Exemplos: CrowdStrike Falcon, Microsoft Defender for Endpoint, SentinelOne

**Segmentação de Rede:**
- Divida a rede em segmentos (VLANs)
- Um ransomware que infecta a estação de trabalho do RH não deve conseguir alcançar o servidor de banco de dados
- Implemente firewalls internos entre segmentos

### 2.3. Detecção de E-mails Maliciosos (Phishing)

A maioria das infecções por ransomware começa por phishing:

```
E-mail suspeito → Usuário abre anexo .docx com macro → 
Macro baixa ransomware → Ransomware cifra arquivos → Prejuízo
```

**Contramedidas:**
- Gateway de e-mail com filtragem de anexos
- Desabilitar macros do Office por padrão (GPO)
- Treinamento anti-phishing com simulações periódicas
- SPF, DKIM, DMARC para autenticação de e-mail legítimo

---

## 3. Defesa contra Keylogger

### 3.1. Autenticação Multifator (MFA / 2FA)

**Este é o controle mais eficaz contra keyloggers.**

Mesmo que o keylogger capture sua senha, o atacante ainda precisa do segundo fator:

| Tipo de 2FA | Como funciona | Vulnerabilidade |
|---|---|---|
| SMS | Código enviado por SMS | SIM swapping |
| App autenticador (TOTP) | Código que muda a cada 30s | Phishing em tempo real |
| Chave física (FIDO2) | Hardware USB/NFC | Muito difícil de atacar |

> **Recomendação**: Use chave física (YubiKey, Google Titan) para contas críticas. É virtualmente impossível de ser comprometido por keylogger.

### 3.2. Detecção de Processos Suspeitos

Keyloggers precisam executar um processo contínuo. Monitore:

```bash
# Windows — listar processos suspeitos
tasklist /fo table | findstr /i "python pynput"

# Linux — monitorar processos que leem /dev/input
lsof /dev/input/event*
```

**Ferramentas de monitoramento:**
- Process Monitor (Windows — Sysinternals)
- Auditd (Linux — auditoria de chamadas de sistema)
- SIEM (Security Information and Event Management) para correlação de eventos

### 3.3. Teclados Virtuais

Bancos e instituições financeiras frequentemente oferecem teclados virtuais:
- O clique não gera eventos de teclado capturáveis por keyloggers de software
- Mas são vulneráveis a *screenloggers* (capturam a tela)
- Solução combinada: teclado virtual + posições aleatórias das teclas a cada uso

### 3.4. Criptografia de Disco

Mesmo que o keylogger salve o log em disco:
- **BitLocker** (Windows), **FileVault** (macOS), **LUKS** (Linux)
- Se o atacante não tiver acesso físico com o disco desbloqueado, o log é ilegível
- Protege principalmente em cenários de roubo do dispositivo

---

## 4. Sandboxing

### O que é Sandboxing?

Sandbox é um ambiente **isolado e controlado** onde arquivos suspeitos podem ser executados sem risco ao sistema principal.

```
Arquivo suspeito 
      ↓
[SANDBOX — Ambiente isolado]
  - Sistema de arquivos virtual
  - Rede simulada ou bloqueada
  - Sem acesso ao hardware real
      ↓
Análise de comportamento (30s a 5 min)
      ↓
Relatório: benigno ✓ / malicioso ✗
```

### Ferramentas de Sandbox

| Ferramenta | Tipo | Uso |
|---|---|---|
| **Cuckoo Sandbox** | Open source | Análise automatizada de malware |
| **Any.run** | Online | Sandbox interativo no navegador |
| **VirusTotal** | Online | Análise por 70+ antivírus |
| **Windows Sandbox** | Nativo Win10/11 | Executar programas suspeitos |
| **Firejail** | Linux | Isolar aplicações |

### Limitações do Sandboxing

Malwares modernos incluem técnicas anti-sandbox:
- **Sleep evasion**: dormem por horas antes de ativar (sandbox analisa por minutos)
- **Environment check**: verificam se rodam em VM (ex: verificam resolução de tela, número de CPUs, arquivos específicos de VM)
- **Human interaction detection**: aguardam movimento de mouse antes de ativar

---

## 5. Conscientização do Usuário

> **"O usuário é o firewall mais importante — e o mais difícil de configurar."**

### Por que a conscientização é fundamental?

| Vetor de Ataque | % dos incidentes |
|---|---|
| Phishing / engenharia social | ~82% |
| Vulnerabilidades técnicas | ~18% |

A maioria dos ataques começa com interação humana — clicar em link, abrir anexo, inserir credenciais em site falso.

### Programa de Conscientização Eficaz

**1. Treinamentos regulares (não apenas uma vez no onboarding):**
- Simulações de phishing mensais
- Módulos curtos (5-10 min) em vez de longas sessões anuais
- Gamificação com pontuação e ranking

**2. Cultura de segurança:**
- Encorajar reporte de e-mails suspeitos sem punição
- "Se você vir algo, diga algo"
- Liderança engajada (C-level como exemplo)

**3. Comunicação clara:**
- "Sua empresa NUNCA pedirá sua senha por e-mail"
- "Links de reset de senha chegam quando VOCÊ solicita"
- "Desconfie de urgência e pressão artificial"

### Sinais de Alerta para Usuários

```
⚠️ E-mail com:
   ├── Urgência exagerada ("sua conta será cancelada em 24h")
   ├── Remetente suspeito (suporte@amaz0n.com)
   ├── Link que não corresponde ao texto exibido
   ├── Anexo inesperado (.exe, .docx com macro)
   └── Erros gramaticais ou ortográficos
```

---

## 6. Resposta a Incidentes

### O que fazer se suspeitar de infecção?

**Ransomware:**
1. ⚡ **Desconecte imediatamente** da rede (cabo ethernet e Wi-Fi)
2. 🚫 **Não pague o resgate** — não garante recuperação e financia criminosos
3. 📞 **Notifique** a equipe de TI/segurança imediatamente
4. 🗂️ **Identifique o backup mais recente** antes da infecção
5. 🔍 **Preserve evidências** (não desligue o computador bruscamente — RAM pode conter a chave)
6. 🛠️ **Restaure a partir do backup** após limpeza completa do sistema

**Keylogger:**
1. 🔒 **Troque todas as senhas** de um dispositivo limpo (não do comprometido!)
2. 📱 **Habilite MFA** em todas as contas imediatamente
3. 🏦 **Notifique bancos e instituições financeiras**
4. 🔍 **Verifique transações** recentes em todas as contas
5. 🧹 **Formate o dispositivo** — não tente apenas remover o keylogger

---

## 7. Frameworks e Referências

| Recurso | Descrição |
|---|---|
| [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework) | Framework de segurança do governo americano |
| [MITRE ATT&CK](https://attack.mitre.org/) | Base de conhecimento de táticas de atacantes |
| [CIS Controls](https://www.cisecurity.org/controls) | 18 controles prioritários de segurança |
| [OWASP Top 10](https://owasp.org/www-project-top-ten/) | Top 10 vulnerabilidades web |
| [Have I Been Pwned](https://haveibeenpwned.com/) | Verifica se seu e-mail foi comprometido |

---

## 8. Reflexão Final

Este projeto de simulação nos ensina uma lição fundamental:

> **Entender como os ataques funcionam é o primeiro passo para defendê-los.**

A cibersegurança moderna exige profissionais que pensem como atacantes para proteger como defensores — conceito conhecido como **"red team thinking"**. Ao simular ransomware e keyloggers em ambiente controlado, desenvolvemos empatia técnica com as vítimas e compreensão real das contramedidas necessárias.

O conhecimento adquirido aqui deve ser sempre usado para **proteger, nunca para atacar**.

---

*Documentação parte do Bootcamp de Cibersegurança — DIO* 🚀
