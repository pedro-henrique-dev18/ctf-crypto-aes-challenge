# CTF - Desafio de Criptografia AES

## Descrição

Este projeto consiste na criação de um desafio do tipo Capture The Flag (CTF) baseado em criptografia simétrica utilizando AES em modo CBC.

O objetivo do desafio é demonstrar vulnerabilidades decorrentes do uso inadequado de chaves e vetores de inicialização (IV), permitindo ao participante explorar falhas de implementação criptográfica.

## Tecnologias utilizadas

- Python
- PyCryptodome
- AES (CBC)
- Base64

## Funcionalidades

- Cifragem de dados utilizando AES
- Decifragem de dados criptografados
- Simulação de vulnerabilidade criptográfica
- Geração e leitura de ciphertext codificado em Base64

## Como executar

Instalar dependências:

```bash
pip install pycryptodome
