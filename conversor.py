#fahrenreit para celsius 

#menu de opções

opcao = int(input("Escolha a opção de conversão:\n1 - Celsius para Fahrenheit\n2 - Fahrenheit para Celsius\n3 - kelvin para celsius\n4 - celsius para kelvin \nDigite a opção: "))



if opcao == 1:
    #celcius para fahrenheit
    celsius = float(input("Digite a temperatura em Celsius:"))
    fahrenheit = (celsius * 9/5) + 32
    print(f"A temperatura em Fahrenheit é: {fahrenheit:.2f}°F")



elif opcao == 2:
#fahrenheit para celsius    

    fahrenheit = float(input("Digite a temperatura em Fahrenheit: "))
    celsius = ((fahrenheit - 32) * 5)/9
    print(f"A temperatura em Celsius é: {celsius:.2f}°C")

elif opcao == 3:
    #celsius para kelvin
    celsius = float(input("Digite a temperatura em Celsius: "))
    kelvin = celsius + 273.15  
    print("A temperatura em Kelvin é: {:.2f} K".format(kelvin))

elif opcao == 4:
    kelvin = float(input("Digite a temperatura em Kelvin: "))
    celsius = kelvin - 273.15
    print("A temperatura em Celsius é: {:.2f} °C".format(celsius))