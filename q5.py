vogais = 0
consoantes = 0
VOGAIS= 'aeiouáéíóúãõàèìòù'
frase = input("digite a frase").lower()
for caractere in frase:
    if caractere.isalpha():
        if caractere in VOGAIS:
         vogais +=1
        else:
         consoantes +=1
print("a frase possui", vogais, "vogais e", consoantes, "consoantes")