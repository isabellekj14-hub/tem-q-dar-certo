renda = int(input("Informe a sua renda: "))
score = int(input("Qual seu score?"))
fiador = input("Você tem um fiador com score 700? (s/n)")

if renda >=2000 and (score >=600 or fiador == "s"):
    print("Emprestimo liberado")
else:
    print("Tente outro banco")