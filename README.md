# sistema-bancario-com-menu-e-botoes
Sistema Bancario no Python usando SQLite  e Customtkinter

Uma aplicação desktop moderna de sistema bancário desenvolvida em **Python**, utilizando **CustomTkinter** para a interface gráfica (GUI) e **SQLite** para a persistência de dados.

# Diferenciais Técnicos (Padrão de Mercado)
Para elevar a maturidade técnica do projeto e torná-lo escalável para o portfólio, apliquei o princípio de **Separação de Conceitos (Separation of Concerns)**, dividindo a aplicação rigidamente em módulos independentes:
* `database.py`: Camada exclusiva de conexão e infraestrutura do banco de dados relacional.
* `funcoes.py`: Camada contendo toda a lógica de negócio pura, validações de segurança e interações SQL, totalmente desacoplada da interface visual.
* `main.py`: Camada responsável estritamente pela renderização da interface e controle de fluxo das telas.
* 
#Funcionalidades
* **Abertura de Contas:** Validação estrita de integridade de dados (CPF único com 11 dígitos, campos obrigatórios e saldo inicial numérico).
* **Depósitos e Saques:** Atualização dinâmica de saldo com validação de fundos e tratamento de erros do SQLite.
* **Histórico de Transações:** Registro automático com carimbo de data/hora para auditoria das operações.
* **Busca de Clientes:** Consulta rápida no banco de dados usando o ID do titular.

#Tecnologias Utilizadas
* **Python 3**
* **CustomTkinter** (UI moderna com suporte nativo a Modo Escuro)
* **SQLite** (Banco de dados relacional embarcado)

#Como Executar o Projeto
- Instale o Custom Tkinter: pip install customtkinter
- Coloque os 3 arquivos no editor e execute o main.py
