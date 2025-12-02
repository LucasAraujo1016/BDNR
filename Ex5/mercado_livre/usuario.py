import uuid

def delete_usuario(db, nome, sobrenome):
    #Delete
    mycol = db.usuario
    myquery = {"nome": nome, "sobrenome":sobrenome}
    mydoc = mycol.delete_one(myquery)
    print("Deletado o usuário ",mydoc)

def create_usuario(db):
    #Insert
    mycol = db.usuario
    print("\nInserindo um novo usuário")
    nome = input("Nome: ")
    sobrenome = input("Sobrenome: ")
    cpf = input("CPF: ")
    key = 1
    end = []
    while (key != 'N'):
        rua = input("Rua: ")
        num = input("Num: ")
        bairro = input("Bairro: ")
        cidade = input("Cidade: ")
        estado = input("Estado: ")
        cep = input("CEP: ")
        endereco = {        #isso nao eh json, isso é chave-valor, eh um obj
            "rua":rua,
            "num": num,
            "bairro": bairro,
            "cidade": cidade,
            "estado": estado,
            "cep": cep
        }
        end.append(endereco) #estou inserindo na lista
        key = input("Deseja cadastrar um novo endereço (S/N)? ")
    mydoc = { "nome": nome, "sobrenome": sobrenome, "cpf": cpf, "end": end }
    x = mycol.insert_one(mydoc)
    print("Documento inserido com ID ",x.inserted_id)

def read_usuario(db, nome):
    #Read
    mycol = db.usuario
    print("Usuários existentes: ")
    if not len(nome):
        mydoc = mycol.find().sort("nome")
        for x in mydoc:
            print(x["nome"],x["cpf"])
    else:
        myquery = {"nome": nome}
        mydoc = mycol.find(myquery)
        for x in mydoc:
            print(x)

def update_usuario(db, nome):
    #Read
    mycol = db.usuario
    myquery = {"nome": nome}
    mydoc = mycol.find_one(myquery)
    print("Dados do usuário: ",mydoc)
    nome = input("Mudar Nome:")
    if len(nome):
        mydoc["nome"] = nome

    sobrenome = input("Mudar Sobrenome:")
    if len(sobrenome):
        mydoc["sobrenome"] = sobrenome

    cpf = input("Mudar CPF:")
    if len(cpf):
        mydoc["cpf"] = cpf

    newvalues = { "$set": mydoc }
    mycol.update_one(myquery, newvalues)

def create_usuario(driver):
    with driver.session() as session:
        print("\n--- Criar Novo Usuário ---")
        nome = input("Nome: ")
        sobrenome = input("Sobrenome: ")
        email = input("Email: ")
        cpf = input("CPF: ")
        
        query = """
        CREATE (u:Usuario {
            id: $id, 
            nome: $nome, 
            sobrenome: $sobrenome, 
            email: $email, 
            cpf: $cpf
        })
        """
        try:
            session.run(query, id=str(uuid.uuid4()), nome=nome, sobrenome=sobrenome, email=email, cpf=cpf)
            print(f"Usuário '{nome} {sobrenome}' criado com sucesso!")
        except Exception as e:
            print(f"Erro ao criar usuário (CPF pode já existir): {e}")

def search_usuario(driver):
    with driver.session() as session:
        print("\n--- Buscar Usuário por CPF ---")
        cpf = input("Digite o CPF do usuário: ")
        
        query = "MATCH (u:Usuario {cpf: $cpf}) RETURN u"
        result = session.run(query, cpf=cpf)
        record = result.single()
        
        if record:
            user_node = record['u']
            print("Usuário encontrado:")
            print(f"  ID: {user_node['id']}")
            print(f"  Nome: {user_node['nome']} {user_node['sobrenome']}")
            print(f"  Email: {user_node['email']}")
            print(f"  CPF: {user_node['cpf']}")
        else:
            print("Usuário não encontrado.")