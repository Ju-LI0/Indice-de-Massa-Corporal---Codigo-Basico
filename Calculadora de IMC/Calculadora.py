#Indice de Massa Corporal
print("Iremos Calcular o seu Indice de Massa Corporal(IMC)") #Uma Leve apresentação
peso = float(input("Me diga o seu peso: ")) # Pega o peso da pessoa
altura = float(input("Me diga a sua altura: ")) # Pega a altura da pessoa

imc = peso/(altura*altura)

if imc <= 18.5:
    print("Abaixo do Peso")
elif imc > 18.5 and imc <= 24.9:
    print("Peso Normal")
elif imc > 24.9 and imc <= 29.9:
    print("Sobrepeso")
else:
    print("Obesidade")