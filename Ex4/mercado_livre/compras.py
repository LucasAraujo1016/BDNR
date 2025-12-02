import uuid
from datetime import datetime

def create_compra(session):
    print("\n--- Registrar Nova Compra ---")
    cpf_usuario = input("CPF do usuário comprador: ")
    nome_produto = input("Nome do produto: ")
    quantidade = int(input("Quantidade: "))

    query_user = "SELECT id FROM usuarios WHERE cpf = %s"
    user = session.execute(query_user, (cpf_usuario,)).one()
    if not user:
        print("Usuário não encontrado.")
        return


    produto_encontrado = None
    rows_prod = session.execute("SELECT id, nome, valor FROM produtos")
    for p in rows_prod:
        if p.nome.lower() == nome_produto.lower():
            produto_encontrado = p
            break
    
    if not produto_encontrado:
        print("Produto não encontrado.")
        return

    compra_id = uuid.uuid4()
    valor_total = produto_encontrado.valor * quantidade
    data_compra = datetime.utcnow()

    query_insert = """
    INSERT INTO compras (id, usuario_id, produto_id, quantidade, valor_total, data_compra) 
    VALUES (%s, %s, %s, %s, %s, %s)
    """
    session.execute(query_insert, (compra_id, user.id, produto_encontrado.id, quantidade, valor_total, data_compra))
    print(f"Compra registrada com sucesso! ID da Compra: {compra_id}")

def list_compras(session):
    print("\n--- Listando Todas as Compras ---")
    query = "SELECT id, produto_id, valor_total, data_compra FROM compras"
    rows = session.execute(query)
    
    compras_encontradas = list(rows)

    if not compras_encontradas:
        print("Nenhum registro de compra encontrado.")
        return

    for compra in compras_encontradas:
        print(f"ID da Compra: {compra.id}")
        print(f"  Produto ID: {compra.produto_id}")
        print(f"  Valor Total: R$ {compra.valor_total:.2f}")
        print(f"  Data: {compra.data_compra}")
        print("-" * 20)


def delete_compra(session):
    print("\n--- Deletar Registro de Compra ---")
    compra_id_str = input("Digite o ID da compra a ser deletada: ")
    
    try:
        compra_id = uuid.UUID(compra_id_str)
    except ValueError:
        print("ID da compra inválido. O ID deve ser um UUID válido.")
        return

    query_select = "SELECT id FROM compras WHERE id = %s"
    compra = session.execute(query_select, (compra_id,)).one()

    if not compra:
        print("Compra com este ID não encontrada.")
        return

    query_delete = "DELETE FROM compras WHERE id = %s"
    session.execute(query_delete, (compra_id,))
    print("Registro de compra deletado com sucesso!")