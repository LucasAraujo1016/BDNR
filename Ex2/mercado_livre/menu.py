from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi
import usuario
import vendedor
import produtos
import compras
import favoritos

uri = "mongodb+srv://estudo:senhadb@mercadolivre.hmjekrw.mongodb.net/?retryWrites=true&w=majority&appName=MercadoLivre"

client = MongoClient(uri, server_api=ServerApi('1'))
global db
db = client.mercadolivre

key = 0
sub = 0
while (key != 'S'):
    print("1-CRUD Usuário")
    print("2-CRUD Vendedor")
    print("3-CRUD Produto")
    print("4-Sistema de Compras")
    print("5-Sistema de Favoritos")
    key = input("Digite a opção desejada: (S para sair) ")

    if (key == '1'):
        print("Menu do Usuário")
        print("1-Create Usuário")
        print("2-Read Usuário")
        print("3-Update Usuário")
        print("4-Delete Usuário")
        sub = input("Digite a opção desejada: (V para voltar) ")
        if (sub == '1'):
            print("Create usuario")
            usuario.create_usuario(db)
            
        elif (sub == '2'):
            nome = input("Read usuário, deseja algum nome especifico? ")
            usuario.read_usuario(db, nome)
        
        elif (sub == '3'):
            nome = input("Update usuário, deseja algum nome especifico? ")
            usuario.update_usuario(db, nome)

        elif (sub == '4'):
            print("delete usuario")
            nome = input("Nome a ser deletado: ")
            sobrenome = input("Sobrenome a ser deletado: ")
            usuario.delete_usuario(db, nome, sobrenome)
            
    elif (key == '2'):
        print("Menu do Vendedor")  
        print("1-Create Vendedor") 
        print("2-Read Vendedor")
        print("3-Update Vendedor")
        print("4-Delete Vendedor")     
        sub = input("Digite a opção desejada: (V para voltar) ")
        if (sub == "1"):
            print("Create Vendedor")
            vendedor.create_vendedor(db)

        elif (sub == "2"):
            nome = input("Read Vendedor, deseja algum nome especifico? ")
            vendedor.read_vendedor(db, nome)

        elif (sub == "3"):
            nome = input("Update Vendedor, deseja algum nome especifico? ")
            vendedor.update_vendedor(db, nome)

        elif (sub == "4"):
            print("Delete Vendedor")
            nome = input("Nome a ser deletado: ")
            sobrenome = input("Sobrenome a ser deletado: ")
            vendedor.delete_vendedor(db, nome, sobrenome)

    elif (key == '3'):
        print("Menu do Produto")
        print("1-Create Produto")
        print("2-Read Produtos")
        print("3-Update Produto")
        print("4-Delete Produto")     
        sub = input("Digite a opção desejada: (V para voltar) ")
        if (sub == "1"):
            print("Create Produto")
            produtos.create_produto(db)
        
        elif (sub == "2"):
            cnpj = input("Read Produto, digite o CNPJ do vendedor que deseja ver os produtos: ")
            produtos.read_produto(db, cnpj)

        elif (sub == "3"):
            produtos.update_produto(db)

        elif (sub == "4"):
            nome = input("Delete Produto, qual produto deseja deletar?")
            produtos.delete_produto(db, nome)
    
    elif (key == '4'):
        print("Menu de Compras")
        print("1-Realizar Compra")
        print("2-Ver Histórico de Compras")
        sub = input("Digite a opção desejada: (V para voltar)")
        if (sub == "1"):
            compras.realizar_compra(db)
        elif (sub == "2"):
            compras.read_compras(db)

    elif (key == '5'):
        print("Menu de Favoritos")
        print("1-Adicionar Favorito")
        print("2-Ver Favoritos")
        print("3-Remover Favorito")
        sub = input("Digite a opção desejada: (V para voltar) ")
        if (sub == "1"):
            favoritos.add_favorito(db)
        elif (sub == "2"):
            favoritos.read_favoritos(db)
        elif (sub == "3"):
            favoritos.remove_favorito(db)
            
print("Tchau Prof...")
