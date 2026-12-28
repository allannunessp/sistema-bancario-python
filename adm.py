import sqlite3

conection = sqlite3.connect("banco.db")
cursor = conection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    conta TEXT NOT NULL UNIQUE,
    valor REAL NOT NULL
)
""")


def abrirConta(nome, conta, valor):
    print("Conta Criada")
    cursor.execute(
        "INSERT INTO users ( nome, conta , valor) VALUES (?,?,?)", (nome, conta, valor)
    )
    conection.commit()

    print("\n")


def atualizar(conta, novo_valor):
    cursor.execute(
        "UPDATE users SET  valor = ? WHERE conta = ? ", ( novo_valor , conta)
    )
    conection.commit()
    if cursor.rowcount == 0:
        print("Erro: Nenhuma conta encontrada com esse número!\n")
    else:
        print(f"Saldo da conta {conta} atualizado para R${novo_valor:.2f}!\n")
    


def deletar(conta):
    cursor.execute("DELETE FROM users WHERE conta = ? ", (conta,))
    conection.commit()
    if cursor.rowcount == 0:
        print("Erro: Nenhuma conta encontrada com esse número!\n")
    else:
        print(f"Conta {conta} deletada com sucesso!\n")
    

def ler():
    print("Contas Registradas: \n")
    tabela_pessoa = cursor.execute("SELECT * FROM users").fetchall()
    for dados in tabela_pessoa:
        print(dados)
    print("\n")


def lerConta(conta):
    dados = cursor.execute(
        "SELECT  nome, conta, valor FROM users WHERE conta = ? ",(conta,)).fetchone()

    if dados is None:
        print(f"Conta '{conta}' não encontrada!\n")
    else:
        nome, conta_db, valor = dados
        print("\n--- DADOS DA CONTA ---")
        print(f"Titular: {nome}")
        print(f"Conta:   {conta_db}")
        print(f"Saldo:   R$ {valor:.2f}")
        print("-" * 22 + "\n")


while True:
    while True:
        try:
            op = int(
                input("Bem vindo ao Sistema bancario ADM\n"
                    "deseja: \n"
                    "1 - Abrir Conta. \n"
                    "2 - Ajustar Valores. \n"
                    "3 - Excluir Conta. \n" 
                    "4 - Consultar Contas \n"
                    "5 - Sair.\n"
                    "Sua Opção :  "
                )
            )
            break
        except ValueError:
            print("Digite uma opção válida")
    if op < 1 or op > 5:
        print("Opção inválida!")
    elif op == 1:
        while True:
            try:
                nome = input("Digite o Nome do Cliente: ")
                conta = int(input("Digite a conta do cliente: "))
                valor = float(input("Dgite o valor que será Aberto: R$"))

                abrirConta(nome=nome, conta=conta, valor=valor)
                break
            except ValueError:
                print("Digite valores válidos")

    elif op == 2 :
        while True:
            try:
                conta = input("Digite o a conta: ")
                novo_valor = float( input( "Digite o Valor: R$"))

                atualizar( conta=conta , novo_valor=novo_valor)
                break
            except ValueError:
                 print("Digite valores válidos\n")

    elif op == 3:
        while True:
            try:
                conta = input("Qual conta deseja deletar? \n" \
                "Conta: ")

                deletar (conta=conta)
                break
            except ValueError:
                    print("Digite valores válidos\n")     

    elif op == 4 :
        while True:
            try:
                sop = int(input( "1 - Conta espeficia. \n" \
                "2 - Todas as Contas. \n" \
                "Digite a Opção:"
                ))
                if sop == 1 or sop == 2:
                    break
                else:
                    print ( " Digite um valor entre 1 e 2.\n")
            except ValueError:
                print("Digite valores válidos\n")
        if sop == 1 :
            while True:
                try:
                    conta = input("Digite a conta: ")
                    lerConta(conta=conta)

                    break
                except ValueError:
                    print("Digite valores válidos\n")
        else:
            ler()
            

    else:
        print("Obrigado pro usar nosso programa!")
        break


conection.close()
