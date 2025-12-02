import neo4j_client
import usuario
import vendedor
import produtos
import compras

# --- Conexão com o Neo4j ---
driver = neo4j_client.get_neo4j_driver()
if not driver:
    exit()

neo4j_client.create_constraints(driver)
print("Conexão com o Neo4j (AuraDB) bem-sucedida!")

key = ''
while (key != 'S'):
    print("\n--- Menu Mercado Livre (Neo4j) ---")
    print("1- Opções de Usuário")
    print("2- Opções de Vendedor")
    print("3- Opções de Produto")
    print("4- Opções de Compra")
    key = input("Digite a opção desejada (S para sair): ").upper()

    if (key == '1'):
        print("\n--- Menu do Usuário ---")
        print("1- Criar Usuário (Insert)")
        print("2- Buscar Usuário (Search)")
        sub = input("Digite a opção desejada (V para voltar): ").upper()
        if (sub == '1'):
            usuario.create_usuario(driver)
        elif (sub == '2'):
            usuario.search_usuario(driver)
            
    elif (key == '2'):
        print("\n--- Menu do Vendedor ---")  
        print("1- Criar Vendedor (Insert)") 
        print("2- Buscar Vendedor (Search)")
        sub = input("Digite a opção desejada (V para voltar): ").upper()
        if (sub == "1"):
            vendedor.create_vendedor(driver)
        elif (sub == "2"):
            vendedor.search_vendedor(driver)

    elif (key == '3'):
        print("\n--- Menu do Produto ---")
        print("1- Criar Produto (Insert)")
        print("2- Buscar Produto (Search)")
        sub = input("Digite a opção desejada (V para voltar): ").upper()
        if (sub == "1"):
            produtos.create_produto(driver)
        elif (sub == "2"):
            produtos.search_produto(driver)
    
    elif (key == '4'):
        print("\n--- Menu de Compras ---")
        print("1- Realizar Compra (Insert)")
        print("2- Buscar Compra (Search)")
        sub = input("Digite a opção desejada (V para voltar): ").upper()
        if (sub == "1"):
            compras.create_compra(driver)
        elif (sub == "2"):
            compras.search_compra(driver)

driver.close()
print("\nConexão com o Neo4j fechada. Tchau!")
