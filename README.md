# 🛡️ Simulação de Malwares em Python — Ambiente Controlado

> ⚠️ **AVISO LEGAL**: Este projeto é **estritamente educacional**. Todo o código foi desenvolvido para fins de aprendizagem em cibersegurança dentro de um ambiente isolado e controlado. **É ilegal e antiético usar estas técnicas contra sistemas reais sem autorização explícita.** O autor não se responsabiliza por qualquer uso indevido.

---

## 📋 Índice

- [Sobre o Projeto](#sobre-o-projeto)
- [Estrutura do Repositório](#estrutura-do-repositório)
- [Ransomware Simulado](#-ransomware-simulado)
- [Keylogger Simulado](#-keylogger-simulado)
- [Reflexão sobre Defesa](#-reflexão-sobre-defesa)
- [Como Executar](#-como-executar)
- [Tecnologias Utilizadas](#-tecnologias-utilizadas)
- [Aprendizados](#-aprendizados)

---

## Sobre o Projeto

Este repositório é o resultado do **Desafio de Projeto de Cibersegurança** da [DIO](https://www.dio.me/), com foco em entender o funcionamento interno de dois dos malwares mais comuns e perigosos:

| Malware | O que faz | Impacto |
|---|---|---|
| **Ransomware** | Criptografa arquivos e exige resgate | Perda de dados, prejuízo financeiro |
| **Keylogger** | Registra teclas digitadas | Roubo de senhas e informações sensíveis |

A simulação nos permite **ver o ataque de dentro**, o que é fundamental para construir defesas eficazes.

---

## Estrutura do Repositório

```
malware-simulado/
│
├── README.md                     # Este arquivo
│
├── ransomware/
│   ├── ransomware_simulado.py    # Script de criptografia/descriptografia
│   ├── gerar_arquivos_teste.py   # Cria arquivos de teste seguros
│   └── arquivos_teste/           # Pasta com arquivos alvo (gerados)
│
├── keylogger/
│   ├── keylogger_simulado.py     # Captura de teclas com envio por e-mail
│   └── log_teclas.txt            # Log gerado (exemplo)
│
├── defesa/
│   └── estrategias_defesa.md     # Documentação completa de defesa
│
└── images/
    └── (capturas de tela)
```

---

## 🔐 Ransomware Simulado

### O que é Ransomware?

Ransomware é um tipo de malware que **criptografa os arquivos da vítima** e exige pagamento (geralmente em criptomoeda) pela chave de descriptografia. Casos famosos incluem o **WannaCry (2017)**, que afetou mais de 200.000 computadores em 150 países, causando prejuízos estimados em US$ 4 bilhões.

### Como funciona (visão técnica simplificada)

```
[Arquivos da Vítima] 
        ↓
[Ransomware gera par de chaves assimétricas]
        ↓
[Cada arquivo é criptografado com chave simétrica (AES)]
        ↓
[A chave AES é criptografada com a chave pública do atacante]
        ↓
[Mensagem de resgate é exibida]
        ↓
[Vítima paga → atacante envia chave privada → descriptografia]
```

### Nossa Simulação

Utilizamos a biblioteca `cryptography` com **Fernet** (implementação de AES-128 em modo CBC com HMAC-SHA256), que é simétrica — suficiente para demonstrar o conceito sem introduzir complexidade desnecessária:

```python
# Trecho ilustrativo
from cryptography.fernet import Fernet

chave = Fernet.generate_key()         # Gera chave aleatória segura
cipher = Fernet(chave)                # Inicializa o cifrador
dados_cifrados = cipher.encrypt(dados) # Cifra os bytes do arquivo
```

**Recursos implementados:**
- ✅ Geração de arquivos de teste com conteúdo fictício
- ✅ Criptografia de todos os arquivos em um diretório alvo
- ✅ Geração de mensagem de resgate (`LEIA_ME_RESGATE.txt`)
- ✅ Descriptografia completa com a chave correta
- ✅ Verificação de integridade pós-descriptografia

---

## ⌨️ Keylogger Simulado

### O que é Keylogger?

Um keylogger é um programa que **registra as teclas digitadas** pelo usuário sem seu conhecimento. Pode ser implementado em software (como neste projeto) ou hardware (dispositivos físicos instalados entre teclado e computador). É frequentemente usado para roubar credenciais, dados bancários e conversas privadas.

### Técnicas de furtividade (abordagem educacional)

| Técnica | Descrição |
|---|---|
| **Thread em background** | O logger roda em thread daemon — não aparece como processo principal |
| **Sem janela visível** | Pode ser empacotado sem console (`pythonw`) |
| **Buffer e flush** | Agrupa teclas antes de salvar, reduz I/O suspeito |
| **Envio por e-mail** | Exfiltra dados sem precisar de acesso físico ao arquivo |

### Nossa Simulação

```python
# Trecho ilustrativo
from pynput import keyboard

def ao_pressionar(tecla):
    with open("log_teclas.txt", "a") as f:
        f.write(str(tecla))  # Registra cada tecla
```

**Recursos implementados:**
- ✅ Captura de teclas alfanuméricas e especiais
- ✅ Registro com timestamp por sessão
- ✅ Envio automático do log por e-mail via SMTP
- ✅ Limpeza automática do log após envio
- ✅ Execução em thread separada (simulação de furtividade)

---

## 🛡️ Reflexão sobre Defesa

> Documentação completa em [`defesa/estrategias_defesa.md`](defesa/estrategias_defesa.md)

### Camadas de proteção (Defesa em Profundidade)

```
┌─────────────────────────────────────────┐
│         CONSCIENTIZAÇÃO DO USUÁRIO       │  ← Camada mais importante
├─────────────────────────────────────────┤
│         POLÍTICAS E PROCEDIMENTOS        │
├─────────────────────────────────────────┤
│    SEGURANÇA DE ENDPOINT (Antivírus)     │
├─────────────────────────────────────────┤
│         FIREWALL & IDS/IPS               │
├─────────────────────────────────────────┤
│         SANDBOXING & VIRTUALIZAÇÃO       │
├─────────────────────────────────────────┤
│    BACKUP E RECUPERAÇÃO (3-2-1 Rule)     │  ← Última linha de defesa
└─────────────────────────────────────────┘
```

### Contra Ransomware
- **Regra 3-2-1 de backup**: 3 cópias, em 2 mídias diferentes, 1 offsite
- Manter sistemas e software atualizados (patches de segurança)
- Não abrir anexos de e-mails suspeitos
- Princípio do menor privilégio (usuários sem admin)
- Soluções EDR (Endpoint Detection and Response)

### Contra Keylogger
- Autenticação multifator (MFA/2FA) — mesmo com a senha, o atacante não entra
- Teclados virtuais para dados sensíveis (bancos)
- Software antivírus atualizado com análise comportamental
- Monitoramento de processos suspeitos
- Criptografia de disco (protege dados em repouso)

---

## 🚀 Como Executar

### Pré-requisitos

```bash
python --version  # Python 3.8+
pip install cryptography pynput
```

### Ransomware Simulado

```bash
# 1. Gerar arquivos de teste
python ransomware/gerar_arquivos_teste.py

# 2. Executar simulação de criptografia
python ransomware/ransomware_simulado.py --modo cifrar

# 3. Descriptografar (usando a chave gerada)
python ransomware/ransomware_simulado.py --modo decifrar
```

### Keylogger Simulado

```bash
# Executar keylogger (pressione ESC para parar)
python keylogger/keylogger_simulado.py

# O log será salvo em log_teclas.txt
```

> 💡 **Dica**: Execute sempre em uma VM ou ambiente virtualizado para máxima segurança.

---

## 🛠️ Tecnologias Utilizadas

| Tecnologia | Uso |
|---|---|
| `Python 3.x` | Linguagem principal |
| `cryptography` | Criptografia Fernet (AES) para o ransomware |
| `pynput` | Captura de eventos de teclado para o keylogger |
| `smtplib` | Envio de e-mail com o log de teclas |
| `threading` | Execução em background do keylogger |
| `argparse` | Interface de linha de comando |

---

## 📚 Aprendizados

Desenvolver este projeto me permitiu compreender:

1. **Ransomware não é magia** — é criptografia forte aplicada de forma maliciosa. A defesa principal é o backup, pois mesmo a melhor criptografia não pode ser quebrada sem a chave.

2. **Keyloggers exploram o elo mais fraco** — o usuário. O MFA é a contramedida mais eficaz pois torna a senha roubada inútil sem o segundo fator.

3. **Furtividade é relativa** — programas maliciosos tentam parecer legítimos, mas ferramentas de análise comportamental (EDR) detectam padrões suspeitos independentemente do nome do processo.

4. **Defesa em profundidade** — nenhuma solução única é suficiente. A segurança eficaz é uma combinação de tecnologia, processos e pessoas.

5. **Ética é inegociável** — o conhecimento de ataque só tem valor quando usado para proteger. A linha entre pesquisador de segurança e criminoso é a autorização e a intenção.

---

## 📄 Licença

Este projeto é disponibilizado apenas para fins educacionais. Veja o arquivo [LICENSE](LICENSE) para detalhes.

---

*Desenvolvido como parte do Bootcamp de Cibersegurança — DIO* 🚀
