# 🔐 Gerenciador de Senhas com Chave Mestra

Este projeto é um **programa simples de gerenciamento de senhas baseado em uma chave mestra**.  
A ideia principal é permitir que você **codifique e recupere suas senhas usando apenas uma chave que existe somente na sua cabeça**.

⚠️ **A chave mestra nunca é salva em arquivo algum, banco de dados ou variável de ambiente.**  
Ela não deve ser compartilhada com ninguém.

---

## ✨ Como funciona

- Você define uma **chave mestra**
- Essa chave é usada para:
  - Codificar (proteger) suas senhas
  - Decodificar (recuperar) suas senhas posteriormente
- Sem a chave mestra, **não é possível recuperar nenhuma senha**
- A segurança do sistema depende totalmente do sigilo dessa chave

---

## 🔐 Modelo de segurança (importante)

Este sistema **não utiliza senha de login tradicional**, e isso é intencional.

Mesmo que alguém:
- tente invadir o sistema
- tenha acesso ao código
- tenha acesso aos arquivos onde as senhas codificadas estão armazenadas

❌ **não será possível obter nenhuma senha em texto puro sem a chave mestra**.

Isso significa que:
- Não é necessário criar uma senha adicional para o sistema
- A **chave mestra é o único elemento crítico de segurança**
- O ponto mais importante é **manter a chave mestra bem guardada**

📌 **Sem a chave mestra, os dados permanecem inúteis para qualquer invasor.**

---

## 👥 Controle de acesso

O acesso ao sistema é controlado por uma lista de pessoas definida no arquivo `.env`.

### Configuração do ambiente 

Você **precisa editar o arquivo `.env.example` para `.env`** e definir a variável `PESSOAS` com os nomes das pessoas autorizadas, separadas por vírgula.]
Depois, com UV instalado na sua máquina voce precisa rodar o seguinte comando no terminal:
**uv sync --update**

Depois é só executar o arquivo `main.py`