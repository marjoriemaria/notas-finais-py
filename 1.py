print("===== O ano letivo começou!! =====")
print(" ")
nome_alu = input("Digite o nome do aluno: ")
print(f"Seja bem-vindo(a), {nome_alu}")
print(" ")
print ("Suas notas serão divididas em:")
print ("1º trimestre:")
print ("prova: 10 pontos")
print ("trabalho: 10 pontos")
print ("atividades: 10 pontos")
print(" ")
print(" Primeiro trimestre")
print(" ")
not_prov1 = int(input("Digite a nota da prova: "))
print(" ")
not_trab1 = int(input("Digite a nota do trabalho: "))
print(" ")
not_ativ1 = int(input("Digite a nota da atividade: "))
soma1 = not_prov1 + not_trab1 + not_ativ1
if soma1 >= 18 :
    print(f"O(a) aluno(a) {nome_alu} foi APROVADO(A) no primeiro trimestre!")
else:
    print(f"O(a) aluno(a) {nome_alu} foi REPROVADO(A) no primeiro trimestre!")
    recuperacao1 = True
    if recuperacao1 == True:
        decisao1 =input("Quer recuperar a nota? s/n ")
        if decisao1 == "s" or "S":
            not_recup1 = int(input("Digite a nota da recuperação: "))
            if not_recup1 >= 18 :
                print(f"O(a) aluno(a) {nome_alu} recuperou a nota!")
                soma1 = not_recup1
            else:
                print(f"O(a) aluno(a) {nome_alu} NÃO recuperou a nota!")
        else:
            print("A decisão é sua!")
print(" ")
print ("Suas notas serão divididas em:")
print ("2º trimestre:")
print ("prova: 10 pontos")
print ("trabalho: 10 pontos")
print ("atividades: 10 pontos")
print(" ")
print(" Segundo trimestre")
print("")
not_prov2 = int(input("Digite a nota da prova: "))
print(" ")
not_trab2 = int(input("Digite a nota do trabalho: "))
print(" ")
not_ativ2 = int(input("Digite a nota da atividade: "))
soma2 = not_prov2 + not_trab2 + not_ativ2
if soma2 >= 18 :
    print(f"O(a) aluno(a) {nome_alu} foi APROVADO(A) no segundo trimestre!")
else:
    print(f"O(a) aluno(a) {nome_alu} foi REPROVADO(A) no segundo trimestre!")
    recuperacao2 = True
    decisao2 =input("Quer recuperar a nota? s/n ")
    if decisao2 == "s" or "S":
        if recuperacao2 == True:
            not_recup2 = int(input("Digite a nota da recuperação: "))
            if not_recup2 >= 18 :
                print(f"O(a) aluno(a) {nome_alu} recuperou a nota!")
                soma2 = not_recup2
            else:
                print(f"O(a) aluno(a) {nome_alu} NÃO recuperou a nota!")
    else:
        print("A decisão é sua!")
print(" ")
print ("Suas notas serão divididas em:")
print ("3º trimestre:")
print ("prova: 10 pontos")
print ("seminário: 10 pontos")
print ("trabalho: 10 pontos")
print ("atividades: 10 pontos")
print(" ")
print(" Terceiro trimestre")
print("")
not_prov3 = int(input("Digite a nota da prova: "))
print(" ")
not_seminario = int(input("Digite a nota do seminário: "))
print(" ")
not_trab3 = int(input("Digite a nota do trabalho: "))
print(" ")
not_ativ3 = int(input("Digite a nota da atividade: "))
soma3 = not_prov3 + not_seminario + not_trab3 + not_ativ3
if soma3 >= 18 :
    print(f"O(a) aluno(a) {nome_alu} foi APROVADO(A) no terceiro trimestre!")
else:
    print(f"O(a) aluno(a) {nome_alu} foi REPROVADO(A) no terceiro trimestre!")
    recuperacao3 = True
    decisao3 =input("Quer recuperar a nota? s/n ")
    if decisao3 == "s" or "S":
        if recuperacao3 == True:
            not_recup3 = int(input("Digite a nota da recuperação: "))
            if not_recup3 >= 18 :
                print(f"O(a) aluno(a) {nome_alu} recuperou a nota!")
                soma3 = not_recup3
            else:
                print(f"O(a) aluno(a) {nome_alu} NÃO recuperou a nota!")
    else:
        print("A decisão é sua!")
print(" ")
print(" ")
print(" ")
print(" ")
print(" ")
print(" ")
print(" ")
print(" ")
somatudo = soma1 + soma2 + soma3
if somatudo >= 90:
    print(f"O(a) aluno(a) {nome_alu} foi APROVADO(A)!!!")
    print("Arraou muitooo!!")
elif somatudo >= 60 :
    print(f"O(a) aluno(a) {nome_alu} foi APROVADO(A)!!!")
    print("Parabéns pelo mínimo!!")
else:
    print(f"O(a) aluno(a) {nome_alu} foi REPROVADO(A)!!!")
    print("Que Horror!!")
    recup_fim = True
    if recup_fim == True:
        print("Você tem o direito de fazer a recuperação final.")
        decisao4 =input("Quer recuperar a nota? s/n ")
        if decisao4 == "s" or "S":
            not_fim = int(input("Digite a nota final: "))
            if not_fim >= 60:
                print("Passou, finalmente né, Jesus amado!")
            else: 
                print("Difícil quando a inteligência não colabora...")
        else:
            print("Vai repetir o ano então, nos veremos novamente ano que vem.")        




