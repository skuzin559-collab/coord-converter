import math

class CoordConverter:
    def to_polar(self, x, y):
        r = math.sqrt(x * x + y * y)
        phi = math.atan2(y, x)
        return r, phi

    def to_cartesian(self, r, phi):
        x = r * math.cos(phi)
        y = r * math.sin(phi)
        return x, y

converter = CoordConverter()

print("Перевод из декартовых в полярные")
x = int(input("X = "))
y = int(input("Y = "))
r, phi = converter.to_polar(x, y)
print("r =", r, "phi =", phi)

print()
print("Перевод из полярных в декартовы")
r = float(input("R = "))
phi = float(input("phi = "))
x, y = converter.to_cartesian(r, phi)
print("x =", x, "y =", y)
