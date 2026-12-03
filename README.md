Coleta de usuários via API
Projeto de estudos desenvolvido em Python que consulta uma API pública, seleciona informações dos usuários e salva os dados em um arquivo CSV.

Tecnologias utilizadas
Python
Requests
API REST
JSON
CSV
Git e GitHub
Dados coletados
Nome
E-mail
Cidade
Empresa
Fluxo do projeto
API → JSON → Python → CSV

Como executar
1. Instalar a biblioteca Requests
py -m pip install requests

2. Executar o programa
py salvar_csv.py

3. Resultado esperado
Arquivo usuarios.csv criado com sucesso!

O programa cria o arquivo usuarios.csv com as colunas:

nome;email;cidade;empresa

API utilizada
https://jsonplaceholder.typicode.com/users

Objetivo
Praticar:

Consumo de API com Python
Leitura de JSON
Listas e dicionários
Estruturas de repetição com for
Funções e return
Tratamento básico de erros HTTP
Criação de arquivos CSV
Versionamento com Git e GitHub