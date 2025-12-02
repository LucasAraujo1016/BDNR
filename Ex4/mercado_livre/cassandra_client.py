from cassandra.cluster import Cluster
from cassandra.auth import PlainTextAuthProvider
import uuid

def get_cassandra_session():
    cloud_config= {
      'secure_connect_bundle': 'C:\\Users\\Lucas Araujo\\OneDrive\\Documentos\\Fatec\\DSM 3\\BDNR\\Ex4\\mercado_livre\\secure-connect-mercadolivre-db.zip'
    }

    CLIENT_ID = "SYSbzQnnpLbzNTAJDZAlnuZa"
    CLIENT_SECRET = "IJB8XTS1Z9teHZO-3e2LPv9J4fZ8s0ACfPp_4X0yU-ZZKATI5QdgL-bhq9k2R38uB,O7nu_sl8s7_lQ,K+6eY9d3Ql2WDRN7sxUq+7bZZ9ZsZDX9vyZGWkucX73A,dkU"

    auth_provider = PlainTextAuthProvider(CLIENT_ID, CLIENT_SECRET)
    cluster = Cluster(cloud=cloud_config, auth_provider=auth_provider)
    session = cluster.connect()

    keyspace = "mercado_livre"
    session.set_keyspace(keyspace)

    return session, cluster

def create_schema(session):
    session.execute("""
    CREATE TABLE IF NOT EXISTS usuarios (
        id UUID PRIMARY KEY,
        nome TEXT,
        sobrenome TEXT,
        email TEXT,
        cpf TEXT
    );
    """)

    session.execute("""
    CREATE TABLE IF NOT EXISTS vendedores (
        id UUID PRIMARY KEY,
        nome TEXT,
        sobrenome TEXT,
        cnpj TEXT
    );
    """)

    session.execute("""
    CREATE TABLE IF NOT EXISTS produtos (
        id UUID PRIMARY KEY,
        nome TEXT,
        valor DOUBLE,
        vendedor_id UUID
    );
    """)

    session.execute("""
    CREATE TABLE IF NOT EXISTS compras (
        id UUID PRIMARY KEY,
        usuario_id UUID,
        produto_id UUID,
        quantidade INT,
        valor_total DOUBLE,
        data_compra TIMESTAMP
    );
    """)
    
    session.execute("CREATE INDEX IF NOT EXISTS ON usuarios (cpf);")
    session.execute("CREATE INDEX IF NOT EXISTS ON vendedores (cnpj);")
    
    print("Schema do Cassandra verificado/criado com sucesso.")