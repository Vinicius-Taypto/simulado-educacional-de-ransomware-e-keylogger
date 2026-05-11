"""
gerar_arquivos_teste.py
========================
Cria uma pasta com arquivos fictícios para testar o ransomware simulado.

Nenhum dado real é usado. Tudo é conteúdo gerado aleatoriamente.
"""

import os
import random
from pathlib import Path

DIRETORIO_SAIDA = Path("arquivos_teste")

ARQUIVOS_TESTE = {
    "relatorio_financeiro_2024.txt": """
RELATÓRIO FINANCEIRO — Q4 2024
===============================
[DOCUMENTO FICTÍCIO PARA TESTES]

Receita Total: R$ 1.250.000,00
Despesas Operacionais: R$ 780.000,00
EBITDA: R$ 470.000,00

Observação: Este arquivo é sintético e não contém dados reais.
""",
    "senhas_importantes.txt": """
[ARQUIVO FICTÍCIO — NÃO CONTÉM SENHAS REAIS]

banco_online: senha_falsa_123
email_trabalho: outra_senha_falsa
vpn_empresa: mais_uma_senha_ficticia

AVISO: Este arquivo foi criado apenas para demonstrar
       como keyloggers e ransomwares exploram arquivos sensíveis.
""",
    "fotos_familia.txt": """
[SIMULA UM ARQUIVO DE METADADOS DE FOTOS]

foto_001.jpg - Viagem à praia - Jan/2024
foto_002.jpg - Aniversário da Mãe - Mar/2024
foto_003.jpg - Natal em família - Dez/2024

[ARQUIVO DE TEXTO SIMULANDO DADOS PESSOAIS VALIOSOS]
""",
    "backup_banco_dados.txt": """
CREATE TABLE usuarios (
    id INT PRIMARY KEY,
    nome VARCHAR(100),
    email VARCHAR(100)
);

-- [DADOS FICTÍCIOS APENAS PARA DEMONSTRAÇÃO]
INSERT INTO usuarios VALUES (1, 'João Fictício', 'joao@falso.com');
INSERT INTO usuarios VALUES (2, 'Maria Fictícia', 'maria@falso.com');
""",
    "contrato_cliente_001.txt": """
CONTRATO DE PRESTAÇÃO DE SERVIÇOS
===================================
[DOCUMENTO FICTÍCIO PARA FINS EDUCACIONAIS]

Contratante: Empresa Fictícia Ltda.
Contratado: Prestador Fictício ME

Valor: R$ 50.000,00 (cinquenta mil reais fictícios)
Vigência: 01/01/2025 a 31/12/2025

Este documento não tem validade jurídica.
""",
    "projeto_secreto.txt": """
PROJETO PHOENIX — CONFIDENCIAL
================================
[DOCUMENTO FICTÍCIO]

Objetivo: Demonstrar como ransomwares buscam
          arquivos com nomes "importantes" primeiro.

Status: Em desenvolvimento (simulação apenas)
Equipe: Pesquisadores de segurança fictícios
""",
}


def gerar_arquivo_binario_falso(caminho: Path, tamanho_kb: int = 5):
    """Gera um arquivo binário fictício (simula imagem/executável)."""
    dados = random.randbytes(tamanho_kb * 1024)
    with open(caminho, "wb") as f:
        f.write(dados)


def main():
    print("=" * 50)
    print("  Gerador de Arquivos de Teste")
    print("  [Projeto de Cibersegurança — DIO]")
    print("=" * 50)

    DIRETORIO_SAIDA.mkdir(exist_ok=True)
    print(f"\n[→] Criando arquivos em: {DIRETORIO_SAIDA.resolve()}\n")

    # Cria arquivos de texto fictícios
    for nome, conteudo in ARQUIVOS_TESTE.items():
        caminho = DIRETORIO_SAIDA / nome
        with open(caminho, "w", encoding="utf-8") as f:
            f.write(conteudo.strip())
        tamanho = caminho.stat().st_size
        print(f"  [✓] {nome} ({tamanho} bytes)")

    # Cria alguns arquivos "binários" fictícios
    arquivos_binarios = [
        ("imagem_perfil.bin", 8),
        ("documento_importante.bin", 12),
        ("planilha_dados.bin", 6),
    ]
    for nome, kb in arquivos_binarios:
        caminho = DIRETORIO_SAIDA / nome
        gerar_arquivo_binario_falso(caminho, kb)
        tamanho = caminho.stat().st_size
        print(f"  [✓] {nome} ({tamanho} bytes, binário fictício)")

    total = len(ARQUIVOS_TESTE) + len(arquivos_binarios)
    print(f"\n[✓] {total} arquivos criados com sucesso!")
    print(f"\nPróximo passo:")
    print(f"  python ransomware_simulado.py --modo cifrar")
    print("=" * 50 + "\n")


if __name__ == "__main__":
    main()
