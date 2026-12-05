#fahrenreit para celsius 

menu = """
========================================
       CONVERSOR DE TEMPERATURA
========================================
  [1] Celsius para Fahrenheit
  [2] Fahrenheit para Celsius
  [3] Kelvin para Celsius
  [4] Celsius para Kelvin
  [5] Fahrenheit para Kelvin
  [6] Kelvin para Fahrenheit
  [7] Celsius para Rømer
  [8] Rømer para Celsius
  [9] Celsius para Newton
  [10] Newton para Celsius
  [11] Celsius para Delisle
  [12] Delisle para Celsius
  [13] Celsius para Réaumur
  [14] Réaumur para Celsius
  [15] Celsius para Rankine     
  [16] Rankine para Celsius
========================================
"""

print(menu)
opcao = int(input("Digite a opção desejada: "))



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

elif opcao == 5:
    fahrenheit = float(input("Digite a temperatura em Fahrenheit:"))
    kelvin = (fahrenheit - 32) * 5/9 + 273.15
    print("A temperatura em Kelvin é: {:.2f} K".format(kelvin))

elif opcao == 6:
    kelvin = float(input("Digite a temperatura em Kelvin: "))
    fahrenheit = (kelvin - 273.15) * 9/5 + 32
    print("A temperatura em Fahrenheit é: {:.2f} °F".format(fahrenheit))

elif opcao == 7:
    celsius = float(input("Digite a temperatura em Celsius:"))
    romer = (celsius * 21/40) + 7.5
    print("A temperatura em Rømer é: {:.2f} °R".format(romer))

elif opcao == 8:
    romer = float(input("Digite a temperatura em Rømer:"))
    celsius = (romer - 7.5) * 40/21
    print("A temperatura em Celsius é: {:.2f} °C".format(celsius))

elif opcao == 9:
    celsius = float(input("Digite a temperatura em Celsius:"))
    newton = celsius * 0.33
    print("A temperatura em Newton é: {:.2f} °N".format(newton))

elif opcao == 10:
    newton = float(input("Digite a temperatura em Newton:"))
    celsius = newton * 100/33
    print("A temperatura em Celsius é: {:.2f} °C".format(celsius))

elif opcao == 11:
    celsius = float(input("Digite a temperatura em Celsius:"))
    delisle = (100 - celsius) * 3/2
    print("A temperatura em Delisle é: {:.2f} °De".format(delisle))

elif opcao == 12:
    delisle = float(input("Digite a temperatura em Delisle:"))
    celsius = 100 - (delisle * 2/3)
    print("A temperatura em Celsius é: {:.2f} °C".format(celsius))

elif opcao == 13:
    celsius = float(input("Digite a temperatura em Celsius:"))
    reaumur = celsius * 0.8
    print("A temperatura em Réaumur é: {:.2f} °Ré".format(reaumur))

elif opcao == 14:
    reaumur = float(input("Digite a temperatura em Réaumur:"))
    celsius = reaumur * 1,25
    print("A temperatura em Celsius é: {:.2f} °C".format(celsius))

elif opcao == 15:
    celsius = float(input("Digite a temperatura em Celsius:"))
    rankine = (celsius * 9/5) + 491.67
    print("A temperatura em Rankine é: {:.2f} °R".format(rankine))

elif opcao == 16:
    rankine = float(input("Digite a temperatura em Rankine:"))
    celsius = (rankine - 491.67) * 5/9
    print("A temperatura em Celsius é: {:.2f} °C".format(celsius))
