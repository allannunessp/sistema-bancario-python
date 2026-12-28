import sqlite3

conection  = sqlite3.connect("banco.db")
cursor = conection

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    conta TEXT NOT NULL UNIQUE,
    valor REAL NOT NULL
)
""")



def abrirConta(nome, conta , valor ):
    print ("Conta Criada")
    cursor.execute("INSERT INTO users ( nome, conta , valor) VALUES (?,?,?)",
                   (nome, conta , valor))
    conection.commit()
    print("\n")

def atualizar(conta, nome, valor):
    print("Atualizar Conta")
    cursor.execute(
        "UPDATE users SET nome = ? , valor = ? WHERE conta = ? ", (nome, conta, valor)
    )
    conection.commit()
    print("\n")


def deletar(nome):
    print(" Deletar Conta")
    cursor.execute(
        "DELETE FROM users WHERE cod = ? ",(
            conta,
        )
    )
    conection.commit()
    print("\n")



def ler():
    print("Contas Registradas")
    tabela_pessoa = cursor.execute("SELECT * FROM users").fetchall()
    for dados in tabela_pessoa:
        print(dados)
    print("\n")    






while True:
    while True:
        try:
            op = int (input (" Bem vindo ao Sistema bancario ADM\n" \
                "deseja: \n" \
                "1 - Abrir Conta. \n" \
                "2 - Ajustar Valores. \n" \
                "3 - Excluir Conta. \n"\
                "4 - Sair.\n" \
                "Sua Opção :  "))
            break
        except ValueError:
             print("Digite uma opção válida")
    if op < 1 or op > 4:
        print("Opção inválida!")
    elif op == 1:
        while True:
            try:
                nome = input("Digite o Nome do Cliente: ")
                conta = int(input("Digite a conta do cliente: "))
                valor = float(input( "Dgite o valor que será Aberto: R$"))

                abrirConta(nome=nome, conta=conta, valor=valor )
                break
            except ValueError:
                print( "Digite valores válidos")
        
    else :
       print ( " Obrigado pro usar nosso programa!")
       break        


conection.close()