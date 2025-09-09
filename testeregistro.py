
print ("para começar o registro digite seu nome")
nome = input ( "digite seu nome aqui:" )
print ("ok", nome ,"seu nome foi salvo nos registros, muito obrigado!")
## campo para digitar nome

while True:
    idade = input("por favor, digite sua idade!").strip()
    if idade.isdigit():
        numero = int(idade)
        break
    print("perdão, digite apenas numeros!")

##campo para digitar idade

print ("tudo bem", nome, "agora que registramos seus dados, aqui estão passos para melhorar sua mira no valorant")
p1 = "tecle ENTER para ver cada passo"
p2 = " primeiro use ferramentas fora do valorant, como aim lab, koovak's, ou algum de sua preferencia"
p3 = "agora abra o valorant, entre no the range (campo de treino) e aqueça por 15 minutos no mínimo"
p4 = "logo após passar os 15  minutos jogue de 3 a 5 mata-mata em equipe"
p5 = "por fim, jogue ranked com confiança"
p6 = "repita esse processo todos os dias"

print (p1)
input()

print(p2)
input()

print(p3)
input()

print(p4)
input()

print(p5)
input()

print(p6)
input()
