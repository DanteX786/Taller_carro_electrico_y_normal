from carro import carro

class carro_electrico(carro):
    def __init__(self,marca,color,velocidad_maxima,bateria_maxima):
        super().__init__(marca, color, velocidad_maxima)
        self.bateria = bateria_maxima
        self.bateria_maxima = bateria_maxima

    def recargar(self):
        self.bateria = self.bateria_max
        return "bateria esta al 100"

    def acelerar(self, aumento):
        if not self.encendido:
            return "no esta perndido, prendalo"
        if self.bateria <= 0:
            return "bateria agotada, carguelo"
    
        mensaje_velocidad = super().acelerar(aumento)

        self.bateria-=5

        return f"{mensaje_velocidad} | bateria {self.bateria} %"

    def __str__(self):
        return f"Carro electrico {self.marca} de color {self.color}"

