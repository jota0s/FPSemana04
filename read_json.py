import json
import sys
import os

def processar_json(caminho_arquivo):
    if not os.path.exists(caminho_arquivo):
        print("Erro: Ficheiro não existe!")
        print("Processo Concluído!")
        return

    if os.path.getsize(caminho_arquivo) == 0:
        print("Erro: Ficheiro Vazio!")
        print("Processo Concluído!")
        return

    try:
        with open(caminho_arquivo, 'r', encoding='utf-8') as f:
            dados = json.load(f)
    except json.JSONDecodeError:
        print("Erro: Ficheiro Não Contém JSON Válido!")
        print("Processo Concluído!")
        return

    # Normaliza chave 'localização' para 'localizacao'
    if "localização" in dados:
        dados["localizacao"] = dados.pop("localização")

    # Verifica campos obrigatórios
    campos_necessarios = ["nome", "idade", "localizacao"]
    if not all(campo in dados for campo in campos_necessarios):
        print("Erro: Campos Obrigatórios em Falta!")
    else:
        print(dados)

    print("Processo Concluído!")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python script.py caminho_para_json")
    else:
        processar_json(sys.argv[1])