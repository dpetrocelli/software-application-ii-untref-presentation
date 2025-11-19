import math
class Punto:
  def __init__(self, x, y, color):
    self.x = x
    self.y = y
    self.color = color

  def distancia_origen(self):
    return math.sqrt(self.x**2 + self.y**2)

  def distancia_a (self, otro_punto):
    return math.sqrt(self.x - otro_punto.x)**2 + (self.y - otro_punto.y)**2
  
  def ver_color (self):
    return self.color

  def __str__(self):
    return f"({self.x}, {self.y})"

punto1 = Punto(10,20,"azul")
punto2 = Punto(3,4,"verde")
print(punto1.distancia_a(punto2))

print(punto1.ver_color())
print(punto2.ver_color())