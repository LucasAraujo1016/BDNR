import cassandra_client
import usuario
import vendedor
import produtos
import compras

# --- Conexão com o Cassandra ---
try:
    session, cluster = cassandra_client.get_cassandra_session()
    cassandra_client.create_schema(session) 
    print("Conexão com o Cassandra (Astra DB) bem-sucedida!")
except Exception as e:
    print(f"Falha ao conectar ou configurar o Cassandra: {e}")
    exit()

key = ''
while (key != 'S'):
    print("\n--- Menu Mercado Livre (Cassandra) ---")
    print("1- Opções de Usuário")
    print("2- Opções de Vendedor")
    print("3- Opções de Produto")
    print("4- Opções de Compra")
    key = input("Digite a opção desejada (S para sair): ").upper()

    if (key == '1'):
        print("\n--- Menu do Usuário ---")
        print("1- Criar Usuário (Insert)")
        print("2- Atualizar Usuário (Update)")
        sub = input("Digite a opção desejada (V para voltar): ").upper()
        if (sub == '1'):
            usuario.create_usuario(session)
        elif (sub == '2'):
            usuario.update_usuario(session)
            
    elif (key == '2'):
        print("\n--- Menu do Vendedor ---")  
        print("1- Criar Vendedor (Insert)") 
        sub = input("Digite a opção desejada (V para voltar): ").upper()
        if (sub == "1"):
            vendedor.create_vendedor(session)

    elif (key == '3'):
        print("\n--- Menu do Produto ---")
        print("1- Criar Produto (Insert)")
        print("2- Buscar Produtos (Search)")
        sub = input("Digite a opção desejada (V para voltar): ").upper()
        if (sub == "1"):
            produtos.create_produto(session)
        elif (sub == "2"):
            produtos.search_produto(session)
    
    elif (key == '4'):
        print("\n--- Menu de Compras ---")
        print("1- Realizar Compra (Insert)")
        print("2- Listar Compras")
        print("3- Deletar Compra (Delete)")
        sub = input("Digite a opção desejada (V para voltar): ").upper()
        if (sub == "1"):
            compras.create_compra(session)
        elif (sub == "2"):
            compras.list_compras(session)
        elif (sub == "3"):
            compras.delete_compra(session)

cluster.shutdown()
print("\nConexão com o Cassandra fechada. Tchau!")
