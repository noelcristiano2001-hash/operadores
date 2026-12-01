#aritmetrico (calculo(+, -, /, *, %, //))

faturamento = 1000
custo = 300
lucro = faturamento - custo 

print(f" o seu lucro foi de {lucro}")

num1 = 10
num2 = 3

print("num1 % num2")

print
# assignement (atribuicao =, +=, *=, :=)

i = 0
while i < 10:
    print ("te amo ")
    i += 1

# comparacao (==, !=, >, <, >=, <=)
if lucro > 500:
    print("a empresa esta dando lucro")
else:
    print("a esmpresa nao esta dando lucro")

#logica(and, or, mot)
if not lucro > 500:
    print("a empresa esta dando lucro")
else:
    print("a empresa nao esta dando lucro")


if not lucro > 500 and not custo  < 200:
    print("a empresa esta funcionando")
else:
    print("a espresa nao está funcionando")

### or (um ou outro):
### usar parentese para ajudar a organizar:

if lucro > 500 or (custo < 200 and faturamento > 800):
    print("exelente empresa")
else:
    print("emrpresa mais ou menos")




#identidade(is)

faturamento = [1000]
custo = [1000]

if faturamento is custo:
    print("nao teve lucro")
else:
    print("pode ter tido lucro ou prejuiso")



#membership (esta dentro da "lista")(is)

vendendor = "lira"
lista_de_vendedor = ["lira", "amanda", "marcos" ]

if vendendor in lista_de_vendedor:
    print(f"{vendendor}, foi encontrado")


vendas = {
    "lira": 1000,
    "amanda": 2000,
    "joao": 300
}

if vendendor in vendas:
    print("meu vendedor")
else:
    print("vendedor nao encontrado")