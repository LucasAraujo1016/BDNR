from bson.objectid import ObjectId

def add_favorito(db):
    usuario_col = db.usuario
    produto_col = db.produto
    vendedor_col = db.vendedor

    cpf_usuario = input("Digite o CPF do usuário: ")
    usuario = usuario_col.find_one({"cpf": cpf_usuario})
    if not usuario:
        print("Erro: Usuário com este CPF não encontrado.")
        return

    nome_produto = input("Digite o nome do produto a ser favoritado: ")
    produto = produto_col.find_one({"nome": nome_produto})
    if not produto:
        print("Erro: Produto não encontrado.")
        return
    
    ja_favoritado = usuario_col.find_one({
        "_id": usuario["_id"],
        "favoritos.id": str(produto["_id"])
    })
    if ja_favoritado:
        print("Este produto já está na sua lista de favoritos.")
        return
    
    vendedor = vendedor_col.find_one({"_id": ObjectId(produto["vendedor_id"])})
    if not vendedor:
        print("Erro: Vendedor do produto não encontrado.")
        return
    
    documento_favorito = {
        "id": str(produto["_id"]),
        "nome": produto["nome"],
        "valor": produto["valor"],
        "vendedor": {
            "id": str(vendedor["_id"]),
            "nome": vendedor["nome"],
            "cnpj": vendedor["cnpj"]
        }
    }

    try:
        usuario_col.update_one(
            {"_id": usuario["_id"]},
            {"$push": {"favoritos": documento_favorito}}
        )
        print(f"\nProduto '{produto['nome']}' adicionado aos favoritos de {usuario['nome']} com sucesso!")
    except Exception as e:
        print(f"Ocorreu um erro ao adicionar o favorito: {e}")

def read_favoritos(db):
    usuario_col = db.usuario

    cpf_usuario = input("Digite o CPF do usuário para ver os favoritos: ")
    usuario = usuario_col.find_one({"cpf": cpf_usuario})
    if not usuario:
        print("Erro: Usuário com este CPF não encontrado.")
        return
    
    print(f"\nFavoritos de {usuario['nome']}:")
    
    if "favoritos" not in usuario or not usuario["favoritos"]:
        print("Nenhum produto favoritado encontrado.")
        return

    for fav in usuario["favoritos"]:
        vendedor_info = fav['vendedor']
        print(f"Produto: {fav['nome']} | Valor: R$ {fav['valor']}")
        print(f"  Vendido por: {vendedor_info['nome']} (CNPJ: {vendedor_info['cnpj']})")
        print("-" * 20)

def remove_favorito(db):
    usuario_col = db.usuario

    cpf_usuario = input("Digite o CPF do usuário: ")
    usuario = usuario_col.find_one({"cpf": cpf_usuario})
    if not usuario:
        print("Erro: Usuário com este CPF não encontrado.")
        return
    
    nome_produto = input("Digite o nome do produto a ser removido dos favoritos: ")

    try:
        result = usuario_col.update_one(
            {"_id": usuario["_id"]},
            {"$pull": {"favoritos": {"nome": nome_produto}}}
        )

        if result.modified_count > 0:
            print(f"Produto '{nome_produto}' removido dos favoritos com sucesso!")
        else:
            print(f"Erro: Produto '{nome_produto}' não encontrado nos favoritos de {usuario['nome']}.")
    except Exception as e:
        print(f"Ocorreu um erro ao remover o favorito: {e}")