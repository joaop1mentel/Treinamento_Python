import pandas as pd
import matplotlib.pyplot as plt
import os
# ===============================
# Carregar Dados
# ===============================

def carregar_excel(caminho):
    try:
        df = pd.read_excel(caminho)
        print("\nArquivo Excel carregado com sucesso!")
        print(df.head())
        return df
    except Exception as e:
        print(f"Erro ao ler o arquivo: {e}")
        return None

def carregar_csv(caminho):
    try:
        df = pd.read_csv(caminho)
        print("\nArquivo CSV carregado com sucesso!")
        print(df.head())
        return df
    except Exception as e:
        print(f"Erro ao ler o arquivo: {e}")
        return None
# ===============================
# Colunas
# ===============================

def listar_colunas(df):
    print("\nColunas disponíveis:")
    for i, col in enumerate(df.columns):
        print(f"{i} - {col}")

def criar_coluna(df):
    print("\nCriar nova coluna")
    nome = input("Nome da nova coluna: ")
    col1 = input("Primeira coluna: ")
    col2 = input("Segunda coluna: ")

    if col1 in df.columns and col2 in df.columns:
        df[nome] = df[col1] * df[col2]
        print(f"Coluna '{nome}' criada com sucesso!")
    else:
        print("Colunas informadas não existem.")

    return df

def atualizar_coluna(df):
    listar_colunas(df)
    antiga = input("\nNome da coluna a alterar: ")
    nova = input("Novo nome da coluna: ")

    if antiga in df.columns:
        df.rename(columns={antiga: nova}, inplace=True)
        print("Coluna renomeada com sucesso!")
    else:
        print("Coluna não encontrada.")

    return df

def deletar_coluna(df):
    listar_colunas(df)
    coluna = input("\nNome da coluna a deletar: ")

    if coluna in df.columns:
        df.drop(columns=[coluna], inplace=True)
        print(f"Coluna '{coluna}' removida.")
    else:
        print("Coluna não encontrada.")

    return df

# ===============================
# Graficos
# ===============================

# ===============================
# Graficos
# ===============================

# ===============================
# EXECUTAR TUDO
# ===============================

# ===============================
# MENU PRINCIPAL
# ===============================
def menu():
    df = None


    while True: 
        os.system('cls' if os.name == 'nt' else 'clear')


        print("\n=== MENU PRINCIPAL ===")
        print("\nCarregar Dados")
        print("\nSeu codigo está em excel ou csv?")
        print("1 - Excel")
        print("2 - CSV")
        print("3 - Sair \n")

        menu = input("Escolha uma opção: ")

        if menu == "1":
            caminho = input("> Digite o caminho do arquivo Excel ou Digite 'v' para voltar: ")
            if caminho.lower() == "v":
                continue

            df = carregar_excel(caminho)
            if df is not None:
                df = menu_secundario(df)
                input("\nPressione ENTER para continuar...")

        elif menu == "2":
            caminho = input("> Digite o caminho do arquivo CSV ou Digite 'v' para voltar: ")
            if caminho.lower() == "v":
                continue
            df = carregar_csv(caminho)
            if df is not None:
                df = menu_secundario(df)
                input("\nPressione ENTER para continuar...")

        elif menu == "3":
            print("Saindo do programa.")
            break
        else:
            print("Opção Inválida.")
            input("Pressione ENTER para continuar...")


def menu_secundario(df):
    
    while True:

        print("\n=== MENU SECUNDARIO ===")
        print("\nO que deseja fazer:")
        print("1 - Acessar CRUD Colunas")
        print("2 - Criar Graficos")
        print("3 - Exportar dados")
        print("4 - Sair \n")

        menu_secundario = input("Escolha uma opção:")

        if menu_secundario == "1":
                df = menu_crud_colunas(df)
            
        elif menu_secundario == "4":
            print("Saindo do programa.")
            break

        else:
            print("Opção Inválida.")
            input("Pressione ENTER para continuar...")



def menu_crud_colunas(df):
    while True:
        print("\n=== CRUD DE COLUNAS ===")
        print("1 - Listar colunas")
        print("2 - Criar coluna")
        print("3 - Atualizar coluna (renomear)")
        print("4 - Deletar coluna")
        print("0 - Voltar")

        opcao = input("Escolha: ")

        if opcao == "1":
           df = listar_colunas(df)

        elif opcao == "2":
            df = criar_coluna(df)

        elif opcao == "3":
            df = atualizar_coluna(df)

        elif opcao == "4":
            df = deletar_coluna(df)

        elif opcao == "0":
            break
        else:
            print("Opção inválida.")

    return df

# ===============================
# PROGRAMA PRINCIPAL
# ===============================

menu()