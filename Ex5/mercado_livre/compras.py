import uuid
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

def create_compra(driver):
    with driver.session() as session:
        print("\n--- Registrar Nova Compra ---")
        cpf_usuario = input("CPF do usuário comprador: ")
        nome_produto = input("Nome do produto a ser comprado: ")
        quantidade = int(input("Quantidade: "))

        query = """
        MATCH (u:Usuario {cpf: $cpf})
        MATCH (p:Produto {nome: $nome_produto})
        CREATE (u)-[c:COMPROU {
            id: $id_compra,
            quantidade: $quantidade,
            valor_total: $valor_total,
            data: $data
        }]->(p)
        RETURN c
        """
        # --- ALTERAÇÃO AQUI: Buscar o valor pelo nome do produto ---
        valor_produto_query = "MATCH (p:Produto {nome: $nome_produto}) RETURN p.valor AS valor"
        result = session.run(valor_produto_query, nome_produto=nome_produto).single()
        
        if not result:
            print("Erro: Produto com o nome informado não encontrado.")
            return

        valor_total = result['valor'] * quantidade
        
        try:
            # --- ALTERAÇÃO AQUI: Passar nome_produto como parâmetro ---
            result_compra = session.run(query, 
                                        cpf=cpf_usuario, 
                                        nome_produto=nome_produto, 
                                        id_compra=str(uuid.uuid4()), 
                                        quantidade=quantidade, 
                                        valor_total=valor_total, 
                                        data=datetime.now())
            if result_compra.single():
                print("Compra registrada com sucesso!")
            else:
                print("Erro: Usuário ou Produto não encontrado. Verifique o CPF e o nome do produto.")
        except Exception as e:
            print(f"Erro ao registrar compra: {e}")

def search_compra(driver):
    with driver.session() as session:
        print("\n--- Buscar Compras de um Usuário ---")
        cpf = input("Digite o CPF do usuário para ver suas compras: ")

        query = """
        MATCH (u:Usuario {cpf: $cpf})-[c:COMPROU]->(p:Produto)
        RETURN u.nome AS nome_usuario, p.nome AS nome_produto, c.quantidade AS quantidade, c.valor_total AS valor, c.data AS data
        """
        results = session.run(query, cpf=cpf)
        records = list(results)

        if records:
            print(f"\nCompras de {records[0]['nome_usuario']}:")
            for record in records:
                print(f"  - Produto: {record['nome_produto']}")
                print(f"    Quantidade: {record['quantidade']}")
                print(f"    Valor Total: R$ {record['valor']:.2f}")
                print(f"    Data: {record['data']}")
                print("-" * 15)
        else:
            print("Nenhuma compra encontrada para este usuário.")