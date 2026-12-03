import requests


def buscar_usuarios():
    resposta = requests.get(
        "https://jsonplaceholder.typicode.com/users",
        timeout=10
    )

    resposta.raise_for_status()

    return resposta.json()


def mostrar_usuario(usuario):
    print(f"Nome: {usuario['name']}")
    print(f"Email: {usuario['email']}")
    print(f"Cidade: {usuario['address']['city']}")
    print(f"Empresa: {usuario['company']['name']}")
    print("-------------------")


usuarios = buscar_usuarios()

for usuario in usuarios:
    mostrar_usuario(usuario)