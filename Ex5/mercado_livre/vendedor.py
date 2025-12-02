import uuid

def delete_vendedor(db, nome, sobrenome):
    vendedor_col = db.vendedor
    produto_col = db.produto
    myquery = {"nome": nome, "sobrenome": sobrenome}
    vendedor = vendedor_col.find_one(myquery)

    if not vendedor:
        print("Vendedor não encontrado.")
        return

    produtos_deletados = produto_col.delete_many({"vendedor_id": vendedor["_id"]})
    print(f"{produtos_deletados.deleted_count} produtos associados foram deletados.")

    vendedor_col.delete_one(myquery)
    print(f"Vendedor '{vendedor['nome']}' deletado com sucesso")

def create_vendedor(db):
    mycol = db.vendedor
    print("\nInserindo um novo vendedor")
    nome = input("Nome: ")
    sobrenome = input("Sobrenome: ")
    cnpj = input("CNPJ: ")
    key = 1
    end = []
    while (key != 'N'):
        rua = input("Rua: ")
        num = input("Num: ")
        bairro = input("Bairro: ")
        cidade = input("Cidade: ")
        estado = input("Estado: ")
        cep = input("CEP: ")
        endereco = {
            "rua": rua,
            "num": num,
            "bairro": bairro,
            "cidade": cidade,
            "estado": estado,
            "cep": cep
        }
        end.append(endereco)
        key = input("Deseja cadastrar um novo endereço (S/N)")
    mydoc = {"nome": nome, "sobrenome": sobrenome, "cnpj": cnpj, "end": end}
    x = mycol.insert_one(mydoc)
    print("Documento inserido com ID ", x.inserted_id)

def create_vendedor(driver):
    with driver.session() as session:
        print("\n--- Criar Novo Vendedor ---")
        nome = input("Nome: ")
        sobrenome = input("Sobrenome: ")
        cnpj = input("CNPJ: ")
        
        query = """
        CREATE (v:Vendedor {
            id: $id, 
            nome: $nome, 
            sobrenome: $sobrenome, 
            cnpj: $cnpj
        })
        """
        try:
            session.run(query, id=str(uuid.uuid4()), nome=nome, sobrenome=sobrenome, cnpj=cnpj)
            print(f"Vendedor '{nome} {sobrenome}' criado com sucesso!")
        except Exception as e:
            print(f"Erro ao criar vendedor (CNPJ pode já existir): {e}")

def read_vendedor(db, nome):
    mycol = db.vendedor
    print("Usuários existentes: ")
    if not len(nome):
        mydoc = mycol.find().sort("nome")
        for x in mydoc:
            print(x["nome"],x["cnpj"])
    else:
        myquery = {"nome": nome}
        mydoc = mycol.find(myquery)
        for x in mydoc:
            print(x)

def update_vendedor(db, nome):
    mycol = db.vendedor
    myquery = {"nome": nome}
    mydoc = mycol.find_one(myquery)
    print("Dados do vendedor: ", mydoc)

    nome = input("Mudar Nome: ")
    if len(nome):
        mydoc["nome"] = nome

    sobrenome = input("Mudar Sobrenome: ")
    if len(sobrenome):
        mydoc["sobrenome"] = sobrenome

    cnpj = input("Mudar CNPJ: ")
    if len(cnpj):
        mydoc["cnpj"] = cnpj

    newvalues = {"$set": mydoc}
    mycol.update_one(myquery, newvalues)

def search_vendedor(driver):
    with driver.session() as session:
        print("\n--- Buscar Vendedor por CNPJ ---")
        cnpj = input("Digite o CNPJ do vendedor: ")
        
        query = "MATCH (v:Vendedor {cnpj: $cnpj}) RETURN v"
        result = session.run(query, cnpj=cnpj)
        record = result.single()
        
        if record:
            vendor_node = record['v']
            print("Vendedor encontrado:")
            print(f"  ID: {vendor_node['id']}")
            print(f"  Nome: {vendor_node['nome']} {vendor_node['sobrenome']}")
            print(f"  CNPJ: {vendor_node['cnpj']}")
        else:
            print("Vendedor não encontrado.")
