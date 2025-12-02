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
        endereco = {        
            "rua":rua,
            "num": num,
            "bairro": bairro,
            "cidade": cidade,
            "estado": estado,
            "cep": cep
        }
        end.append(endereco) 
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

def create_usuario(session):
    print("\n--- Criar Novo Usuário ---")
    nome = input("Nome: ")
    sobrenome = input("Sobrenome: ")
    email = input("Email: ")
    cpf = input("CPF: ")
    user_id = uuid.uuid4()

    query = "INSERT INTO usuarios (id, nome, sobrenome, email, cpf) VALUES (%s, %s, %s, %s, %s)"
    session.execute(query, (user_id, nome, sobrenome, email, cpf))
    print(f"Usuário '{nome} {sobrenome}' criado com sucesso!")

def update_usuario(session):
    print("\n--- Atualizar Usuário ---")
    cpf = input("Digite o CPF do usuário que deseja atualizar: ")
    
    query_select = "SELECT id, nome, sobrenome, email FROM usuarios WHERE cpf = %s"
    user = session.execute(query_select, (cpf,)).one()

    if not user:
        print("Usuário não encontrado.")
        return

    print(f"Usuário encontrado: {user.nome} {user.sobrenome} ({user.email})")
    novo_nome = input(f"Novo nome (atual: {user.nome}): ") or user.nome
    novo_sobrenome = input(f"Novo sobrenome (atual: {user.sobrenome}): ") or user.sobrenome

    query_update = "UPDATE usuarios SET nome = %s, sobrenome = %s WHERE id = %s"
    session.execute(query_update, (novo_nome, novo_sobrenome, user.id))
    print("Usuário atualizado com sucesso!")