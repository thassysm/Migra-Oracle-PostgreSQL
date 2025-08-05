# 🔄 Sincronização de Dados Oracle ➝ PostgreSQL

Este projeto realiza a sincronização de dados clínicos entre um banco Oracle e um PostgreSQL, verificando diferenças por `DT_ATUALIZACAO` e 
atualizando os registros automaticamente.

## ⚙️ Recursos

- Leitura incremental por data
- Comparação entre fontes Oracle e PostgreSQL
- Atualização de registros divergentes
- Exceções tratadas com rollback
- Logs detalhados de operação

## 📦 Tecnologias

- Python
- cx_Oracle
- psycopg2
- PostgreSQL
- Oracle
