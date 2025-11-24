from config import DB_CONFIG

print(DB_CONFIG['host'])

db_connection = 'postgresql://fotoroot:foto789@10.3.214.139:5432/fotocatcher'
print(db_connection)
db_connection_conf =f'postgresql://{DB_CONFIG["user"]}:{DB_CONFIG["password"]}@{DB_CONFIG["host"]}:{DB_CONFIG["port"]}/{DB_CONFIG["database"]}'
# print(f'postgresql://{DB_CONFIG["user"]}:{DB_CONFIG["password"]}@{DB_CONFIG["host"]}:{DB_CONFIG["port"]}/{DB_CONFIG["database"]}')
print(db_connection_conf)