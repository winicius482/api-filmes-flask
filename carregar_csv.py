import os
import sqlite3
import pandas as pd

# Pasta onde este script está
pasta = os.path.dirname(os.path.abspath(__file__))

# 1️⃣ Lê o arquivo CSV com os filmes
df = pd.read_csv(os.path.join(pasta, "filmes.csv"))

# 2️⃣ Cria (ou abre) o banco de dados SQLite local
conn = sqlite3.connect(os.path.join(pasta, "filmes.db"))

# 3️⃣ Salva o DataFrame como tabela chamada 'filmes'
df.to_sql("filmes", conn, if_exists="replace", index=False)

# 4️⃣ Fecha a conexão
conn.close()

print("✅ Banco de dados 'filmes.db' criado com sucesso!")


