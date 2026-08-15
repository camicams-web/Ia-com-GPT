n1 = float(input ("Digite a primeira nota do aluno"))
n2 = float(input ("Digite a segunda nota do aluno"))
n3 = float(input ("Digite a terceria nota do aluno"))
n4 = float(input ("Digite a quarta nota do aluno"))

média = (n1+n2+n3+n4)/ 4

print(f"A média do aluno é {média:.2f}")

if média >=7:
    print("Aluno aprovado!")
else:
    print ("Aluno reprovado! Estude mais no proximo ano!")
