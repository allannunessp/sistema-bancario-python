import sqlite3

conection =  sqlite3.connect("banco.db")
cursor = conection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    conta TEXT NOT NULL UNIQUE,
    valor REAL NOT NULL
)
""")

def log ( conta , nome):
    dados = cursor.execute (
        "SELECT nome, conta , valor  FROM users WHERE conta =? AND nome = ?  ",(conta,nome)
    ).fetchone()

    if dados is None:
        print(f"Conta '{conta}' não encontrada!\n")
        return False
    else:
        print(f"Acesso liberado, {nome}!")
        return True    

def saque (conta , valor_saque):
    dados = cursor.execute(
        "SELECT valor FROM users WHERE conta = ? ",
        (conta,)
    ).fetchone()

    if dados is None:
        print(f"Conta '{conta}' não encontrada!\n")
        return 

    saldo_atual = dados[0]

    if valor_saque > saldo_atual:
        print(f"Saldo insuficiente! Seu saldo atual é R$ {saldo_atual:.2f}\n")
        return
    
    novo_saldo = saldo_atual - valor_saque
    cursor.execute(
        "UPDATE users SET valor = ? WHERE conta = ?",
        (novo_saldo, conta)
    )
    conection.commit()
    print(f"Saque de R$ {valor_saque:.2f} realizado! Novo saldo: R$ {novo_saldo:.2f}\n")

def deposito (conta , valor_deposito):
    dados = cursor.execute(
        "SELECT valor FROM users WHERE conta = ? ",
        (conta,)
    ).fetchone()

    if dados is None:
        print(f"Conta '{conta}' não encontrada!\n")
        return 

    saldo_atual = dados[0]
    
    novo_saldo = saldo_atual + valor_deposito
    cursor.execute(
        "UPDATE users SET valor = ? WHERE conta = ?",
        (novo_saldo, conta)
    )
    conection.commit()
    print(f"Depósito de R$ {valor_deposito:.2f} realizado! Novo saldo: R$ {novo_saldo:.2f}\n")

def tranfer ( conta , valor_transf , conta_transf):
     # 1 protetor
     if conta == conta_transf:
        print("Erro: A conta de destino não pode ser a mesma de origem!\n")
        return

     # 2 Busca valida
     dados_origem = cursor.execute(
        "SELECT valor FROM users WHERE conta = ? ",
        (conta,)
    ).fetchone()

     if dados_origem is None:
        print(f"Conta de origem '{conta}' não encontrada!\n")
        return 

     saldo_origem = dados_origem[0]


     # 3 Saldo suficiente
     if valor_transf> saldo_origem:
        print(f"Saldo insuficiente! Seu saldo atual é R$ {saldo_origem:.2f}\n")
        return

     
     # 4 validar conta  
     dados_destino = cursor.execute(
        "SELECT valor FROM users WHERE conta = ?",
        (conta_transf,)
    ).fetchone()

     if dados_destino is None:
        print(f"Conta de destino '{conta_transf}' não encontrada!\n")
        return

     saldo_destino = dados_destino[0]

     #5 executar 
    
     novo_saldo_origem = saldo_origem - valor_transf
     novo_saldo_destino = saldo_destino + valor_transf

     cursor.execute(
        "UPDATE users SET valor = ? WHERE conta = ?",
        (novo_saldo_origem, conta)
    )
     cursor.execute(
        "UPDATE users SET valor = ? WHERE conta = ?",
        (novo_saldo_destino, conta_transf)
    )

    # 6. Salva 
     conection.commit()
     print(f"Transferência de R$ {valor_transf:.2f} para a conta {conta_transf} realizada!")
     print(f"Seu novo saldo: R$ {novo_saldo_origem:.2f}\n")

def saldo (conta):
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
    try:
        conta = input("Bem vindo ao banco Coral \n" \
        "Digite sua conta :")
        nome = input("\nDIgite seu nome: " )
        
        if log(conta=conta ,nome=nome):
            break

        
    except ValueError:
        print ("\nNome ou Conta estão errados, por favor, tente outra vez\n")

while True:
    while True:
        try: 
            op = int(input("\n----------------Banco Coral----------------\n" \
            f"Qual operação deseja realizar {nome} ? \n" \
            "1 - Saque \n" \
            "2 - Depósito \n" \
            "3 - Tranferencia e PIX \n" \
            "4 - Consultar Saldo\n" \
            "5 - Sair\n" \
            "\nOpcão: "
            ))
            break
        except ValueError:
            print("Digite uma opção valida!\n")
    if op < 1 or op > 6 :
        print("Opção invalida!")
    elif op == 1:
        while True:
            try:
                saquev = float(input("\nDigite o valor de deseja sacar: R$"))

                if saquev <= 0:
                    print("o valor deve ser superior a R$0.00")
                else:
                    break
            except ValueError:
                print("Digite um valor numerico!")

        saque ( conta=conta , valor_saque=saquev )
    elif op == 2:
        while True:
                try:
                    depositov = float(input("\nDigite o valor de deseja depositar: R$"))
        
                    if depositov <= 0:
                            print("o valor deve ser superior a R$0.00")
                    else:
                        break
                except ValueError:
                        print("Digite um valor numerico!")
        
        deposito( conta=conta , valor_deposito=depositov )
    elif op == 3:
        while True:
            try:
                trasnferv = float(input("\nDigite o valor que deseja transferir: R$"))
                trasnferc = input("\nDigite a conta que sera contemplada: ")
                if trasnferv<= 0:
                    print("o valor deve ser superior a R$0.00")
                elif trasnferc == "":
                    print("Digite um número de conta válido!")
                else:
                    break
            except ValueError:
                print("Digite um valor numerico!")
                
        tranfer( conta=conta , valor_transf=trasnferv, conta_transf=trasnferc)
    elif op == 4:
        saldo(conta=conta)
    else:
        print("\nEstaremos encerrando as operações!\n")
        break 

print("\nObrigado por usar o banco Python\n\n")