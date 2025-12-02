from datetime import datetime
from bson import ObjectId

def realizar_compra(db):
    usuario_col = db.usuario
    produto_col = db.produto
    vendedor_col = db.vendedor
    compra_col = db.compra

    cpf_usuario = input("Digite o CPF do usuário que está comprando: ")
    usuario = usuario_col.find_one({"cpf": cpf_usuario})
    if not usuario:
        print("Erro: Usuário com este CPF não encontrado.")
        return
    
    nome_produto = input("Digite o nome do produto a ser comprado: ")
    produto = produto_col.find_one({"nome": nome_produto})
    if not produto:
        print("Erro: Produto não encontrado.")
        return
    
    vendedor = vendedor_col.find_one({"_id": ObjectId(produto["vendedor_id"])})
    if not vendedor:
        print("Erro: Vendedor do produto não encotrado. Inconsistência no banco de dados.")
        return

    try:
        quantidade = int(input(f"Digite a quantidade de '{nome_produto}' a ser comprado: "))
        if quantidade <= 0:
            print("A quantidade deve ser um número positivo.")
            return
    except ValueError:
        print("Erro: Quantidade inválida.")
        return
    
    documento_compra = {
        "data_compra": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "quantidade": str(quantidade),
        "usuario": [
            {
                "id": str(usuario["_id"]),
                "nome": usuario["nome"],
                "cpf": usuario["cpf"]
            }
        ],
        "produto": [
            {
                "id": str(produto["_id"]),
                "nome": produto["nome"],
                "valor": produto["valor"],
                "vendedor": [
                    {
                        "id": str(vendedor["_id"]),
                        "nome": vendedor["nome"],
                        "cnpj": vendedor["cnpj"]
                    }
                ]
            }
        ]
    }

    try:
        compra_id = compra_col.insert_one(documento_compra).inserted_id
        print(f"\nCompra realizada com sucesso! ID da compra: {compra_id}")
        print(f"Usuário: {usuario['nome']}")
        print(f"Produto: {produto['nome']}, Quantidade: {quantidade}")
        valor_total = float(produto['valor']) * quantidade 
        print(f"Valor Total: R$ {valor_total:.2f}")
    except Exception as e:
        print(f"Ocorreu um erro ao registrar a compra: {e}")

def read_compras(db):
    compra_col = db.compra
    print("\nHistórico de compras")
    compras = list(compra_col.find())

    if not compras:
        print("Nenhuma compra registrada.")
        return

    for compra in compras:
        try:
            usuario_info = compra['usuario'][0]
            produto_info = compra['produto'][0]
            
            quantidade = int(compra['quantidade'])
            valor_unitario = float(produto_info['valor'])
            valor_total = quantidade * valor_unitario

            print(f"ID compra: {compra['_id']}")
            print(f"  Data: {compra['data_compra']}")
            print(f"  Usuário: {usuario_info['nome']} (CPF: {usuario_info['cpf']})")
            print(f"  Produto: {produto_info['nome']} | Quantidade: {quantidade} | Valor Unit.: R$ {valor_unitario:.2f}")
            print(f"  Valor Total: R$ {valor_total:.2f}")
            print("-" * 20)
        except (KeyError, IndexError, ValueError):
            print(f"Registro de compra malformado encontrado: {compra['_id']}")
            print("-" * 20)