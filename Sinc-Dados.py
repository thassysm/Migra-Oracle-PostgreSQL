import cx_Oracle
import psycopg2
from psycopg2.extras import execute_values
from datetime import datetime, timedelta
import logging
import os

# Configurar logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# Variáveis de ambiente (defina em .env ou no sistema)
ORACLE_CONN_STRING = os.getenv("ORACLE_CONN_STRING", "usuario/senha@host:porta/SID")
PG_DBNAME = os.getenv("PG_DBNAME", "postgres")
PG_USER = os.getenv("PG_USER", "postgres")
PG_PASSWORD = os.getenv("PG_PASSWORD", "senha")
PG_HOST = os.getenv("PG_HOST", "localhost")
PG_PORT = os.getenv("PG_PORT", "5432")

def conectar_oracle():
    try:
        conn = cx_Oracle.connect(ORACLE_CONN_STRING)
        logging.info("Conexão com Oracle estabelecida.")
        return conn
    except cx_Oracle.DatabaseError as e:
        logging.error(f"Erro ao conectar no Oracle: {e}")
        raise

def conectar_postgres():
    try:
        conn = psycopg2.connect(
            dbname=PG_DBNAME,
            user=PG_USER,
            password=PG_PASSWORD,
            host=PG_HOST,
            port=PG_PORT
        )
        logging.info("Conexão com PostgreSQL estabelecida.")
        return conn
    except psycopg2.Error as e:
        logging.error(f"Erro ao conectar no PostgreSQL: {e}")
        raise

# ... (restante do código permanece igual até o final)
