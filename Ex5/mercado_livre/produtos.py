import uuid

def delete_produto(db, nome):
    mycol = db.produto
    vendedor_col = db.vendedor
    cnpj_vendedor = input("Digite o CNPJ do vendedor do produto a ser deletado: ")
    vendedor = vendedor_col.find_one({"cnpj": cnpj_vendedor})

    if not vendedor:
        print("Erro: Vendedor com este CNPJ não encontrado.")
        return
    
    myquerry = {"nome": nome, "vendedor_id": vendedor["_id"]}
    result = mycol.delete_one(myquerry)

    if result.deleted_count > 0:
        print(f"Produto '{nome}' do vendedor '{vendedor['nome']}' foi deletado.")
    else:
        print(f"Produto '{nome}' não encontrado para este vendedor")

def create_produto(db):
    mycol = db.produto
    vendedor_col = db.vendedor
    print("\nInserindo um novo produto")
    cnpj_vendedor = input("Digite o CNPJ do vendedor: ")
    vendedor = vendedor_col.find_one({"cnpj": cnpj_vendedor})

    if not vendedor:
        print("Erro: Vendedor com este CNPJ não encontrado.")
        return
    
    nome = input("Nome: ")
    valor = input("Valor: ")

    mydoc = {
        "nome": nome,
        "valor": valor,
        "vendedor_id": vendedor["_id"]
    }
    x = mycol.insert_one(mydoc)
    print(f"Produto '{nome}' criado com ID {x.inserted_id} e associado ao vendedor '{vendedor['nome']}'.")
    
def read_produto(db, cnpj_vendedor):
    mycol = db.produto
    vendedor_col = db.vendedor
    vendedor = vendedor_col.find_one({"cnpj": cnpj_vendedor})

    if not vendedor:
        print("Erro: Vendedor com este CNPJ não encontrado.")
        return

    print(f"Produtos do vendedor '{vendedor['nome']}': ")

    mydoc = mycol.find({"vendedor_id": vendedor['_id']}).sort("nome")
    count = 0
    for x in mydoc: 
        print(f"- {x['nome']} (Valor: {x['valor']})")
        count += 1

    if count == 0:
        print("Nenhum produto encontrado para este vendedor.")

def update_produto(db):
    mycol = db.produto
    vendedor_col = db.vendedor
    cnpj_vendedor = input("Digite o CNPJ do vendedor para listar seus produtos: ")
    vendedor = vendedor_col.find_one({"cnpj": cnpj_vendedor})

    if not vendedor:
        print("Erro: Vendedor com este CNPJ não encontrado.")
        return

    nome_produto = input("Digite o nome do produto que deseja atualizar: ")

    myquerry = {"nome": nome_produto, "vendedor_id": vendedor["_id"]}
    mydoc = mycol.find_one(myquerry)

    if not mydoc:
        print(f"Erro: Produto '{nome_produto}' não encontrado para o vendedor '{vendedor['nome']}'.")

    print("Dados atuais do produto: ", mydoc)

    nome = input("Mudar Nome: ")
    if len(nome):
        mydoc["nome"] = nome
    
    valor = input("Mudar Valor: ")
    if len(valor):
        mydoc["valor"] = valor

    newvalues = {"$set": mydoc}
    mycol.update_one(myquerry, newvalues)
    print("Produto atualizado com sucesso.")

def create_produto(driver):
    with driver.session() as session:
        print("\n--- Criar Novo Produto ---")
        nome = input("Nome do produto: ")
        valor = float(input("Valor do produto: "))
        cnpj_vendedor = input("CNPJ do vendedor que vende este produto: ")

        query = """
        MATCH (v:Vendedor {cnpj: $cnpj})
        CREATE (p:Produto {id: $id, nome: $nome, valor: $valor})
        CREATE (v)-[:VENDE]->(p)
        RETURN p
        """
        try:
            result = session.run(query, cnpj=cnpj_vendedor, id=str(uuid.uuid4()), nome=nome, valor=valor)
            if result.single():
                print(f"Produto '{nome}' criado e associado ao vendedor.")
            else:
                print("Erro: Vendedor com o CNPJ informado não foi encontrado.")
        except Exception as e:
            print(f"Erro ao criar produto: {e}")

def search_produto(driver):
    with driver.session() as session:
        print("\n--- Buscar Produto por Nome ---")
        nome = input("Digite o nome do produto: ")

        # Usamos CONTAINS para uma busca parcial (case-sensitive)
        query = "MATCH (p:Produto) WHERE p.nome CONTAINS $nome RETURN p"
        result = session.run(query, nome=nome)
        records = list(result)

        if records:
            print(f"Encontrado(s) {len(records)} produto(s):")
            for record in records:
                prod_node = record['p']
                print(f"  - ID: {prod_node['id']}, Nome: {prod_node['nome']}, Valor: R$ {prod_node['valor']:.2f}")
        else:
            print("Nenhum produto encontrado com esse nome.")