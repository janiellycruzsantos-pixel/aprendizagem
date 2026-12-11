from abc import ABC, abstractmethod
import math


class FormaGeometrica(ABC):
    @abstractmethod
    def calcular_area(self):
        pass


class Quadrado(FormaGeometrica):
    def __init__(self, lado):
        self.lado = lado

    def calcular_area(self):
        return self.lado ** 2


class Retangulo(FormaGeometrica):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def calcular_area(self):
        return self.base * self.altura


class Circulo(FormaGeometrica):
    def __init__(self, raio):
        self.raio = raio

    def calcular_area(self):
        return math.pi * self.raio ** 2


quadrado = Quadrado(4)
retangulo = Retangulo(5, 3)
circulo = Circulo(2)
print("Área do quadrado:", quadrado.calcular_area())
print("Área do retângulo:", retangulo.calcular_area())
print("Área do círculo:", round(circulo.calcular_area(), 2))
