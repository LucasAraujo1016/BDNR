from neo4j import GraphDatabase

URI = "neo4j+s://d55fe05d.databases.neo4j.io"
USER = "neo4j"
PASSWORD = "BHpp581wSvqhogOIaRNMUW9uYcHFz7TsGnb4Szpntcs"

def get_neo4j_driver():
    """Cria e retorna uma instância do driver do Neo4j."""
    try:
        driver = GraphDatabase.driver(URI, auth=(USER, PASSWORD))
        driver.verify_connectivity()
        return driver
    except Exception as e:
        print(f"Falha ao conectar com o Neo4j: {e}")
        return None

def create_constraints(driver):
    """Cria restrições de unicidade para evitar dados duplicados."""
    with driver.session() as session:
        session.run("CREATE CONSTRAINT IF NOT EXISTS FOR (u:Usuario) REQUIRE u.cpf IS UNIQUE")
        session.run("CREATE CONSTRAINT IF NOT EXISTS FOR (v:Vendedor) REQUIRE v.cnpj IS UNIQUE")
        session.run("CREATE CONSTRAINT IF NOT EXISTS FOR (p:Produto) REQUIRE p.id IS UNIQUE")
    print("Restrições (constraints) do Neo4j verificadas/criadas.")