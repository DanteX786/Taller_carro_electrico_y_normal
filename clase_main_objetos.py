from carro import carro 
from carro_electrico import carro_electrico

carro_gasolina = carro("Mazda", "Rojo", 180)

print (carro_gasolina.encender())
print (carro_gasolina.acelerar(60))
print (carro_gasolina.frenar())
print (carro_gasolina, "\n")

carro_electrico = carro_electrico ("Volvo", "Negro", 250, 100)

print (carro_electrico.encender())
print (carro_electrico.acelerar(100))
print (carro_electrico.acelerar(200))
print (carro_electrico.frenar())
print (carro_electrico)

