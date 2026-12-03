import csv
import requests


def buscar_usuarios():
    resposta = requests.get(
        "https://jsonplaceholder.typicode.com/users",
        timeout=10
    )

    resposta.raise_for_status()

    return resposta.json()


def salvar_usuarios_csv(usuarios):
    with open(
        "usuarios.csv",
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as arquivo:

        campos = ["nome", "email", "cidade", "empresa"]

        escritor = csv.DictWriter(
            arquivo,
            fieldnames=campos,
            delimiter=";"
        )

        escritor.writeheader()

        for usuario in usuarios:
            escritor.writerow({
                "nome": usuario["name"],
                "email": usuario["email"],
                "cidade": usuario["address"]["city"],
                "empresa": usuario["company"]["name"]
            })


usuarios = buscar_usuarios()

salvar_usuarios_csv(usuarios)

print("Arquivo usuarios.csv criado com sucesso!")