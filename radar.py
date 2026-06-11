velocidade = float(input("Qual a velocidade do carro? "))
if velocidade > 90:
    print("MULTADO! Você ultrapassou limite de velocidade da via de 90km/h")
    multa = (velocidade - 90) * 7 #Calcula o valor da multa baseando-se em 7 reais por cada km/h ultrapassado
    print("Você deve pagar uma multa de R${:.2f}!".format(multa))
print("Tenha um bom dia!, diriga com segurança")