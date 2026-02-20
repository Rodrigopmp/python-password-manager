# 🛡️ Python Password Manager

Este é um gerenciador de senhas local desenvolvido em **Python**, que utiliza criptografia simétrica de nível industrial para armazenar credenciais de forma segura. O projeto foca em segurança robusta através da derivação de chaves e proteção contra ataques de força bruta.

## 🚀 Diferenciais Técnicos

Diferente de gerenciadores simples, este projeto implementa:

* **PBKDF2 (Password-Based Key Derivation Function 2)**: Utiliza o algoritmo **SHA-256** com **390.000 iterações** para transformar sua senha-mestre em uma chave criptográfica forte. Isso dificulta ataques de *brute force*.
* **Criptografia Fernet (AES-128)**: Garante que os dados salvos não possam ser lidos nem modificados sem a chave correta.
* **Salting**: Gera um *salt* aleatório único para cada instalação, garantindo que mesmo senhas-mestre iguais gerem chaves diferentes.

## 🛠️ Tecnologias Utilizadas

* **Python 3**
* **Cryptography.io**: Biblioteca padrão para segurança em Python.
* **Base64**: Para codificação de chaves.

## 📂 Estrutura do Projeto

* `main.py`: Código principal com a lógica de criptografia e interface de usuário.
* `chave.key`: Armazena o *salt* gerado (essencial para reconstruir a chave).
* `passwords.txt`: Banco de dados local com as credenciais criptografadas.

## ⚙️ Como Instalar e Usar

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/Rodrigopmp/python-password-manager.git
   cd python-password-manager
                            ```
2. **instale as dependências:**
    pip install -r requirements.txt

3. **Execute o programa:**
    python main.py
    

🔐 Segurança e Boas Práticas

Este repositório utiliza um arquivo .gitignore para garantir que dados sensíveis (passwords.txt e chave.key) não sejam enviados para o controle de versão. Em um cenário real, nunca compartilhe esses arquivos, pois eles contêm o segredo para acessar suas senhas.

Desenvolvido por Rodrigo Perri Mendes Pinheiro
Estudante de Ciência da Computação - Instituto Mauá de Tecnologia
    