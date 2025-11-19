import math
class Punto:
  def __init__(self, x, y):
    self.x = x
    self.y = y

  def distancia_origen(self):
    return math.sqrt(self.x**2 + self.y**2)

  def distancia_a (self, otro_punto):
    return math.sqrt(self.x - otro_punto.x)**2 + (self.y - otro_punto.y)**2

  def __str__(self):
    return f"({self.x}, {self.y})"

punto1 = Punto(10,20)
punto2 = Punto(3,4)
print(punto1.distancia_a(punto2))