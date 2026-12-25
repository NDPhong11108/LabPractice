import math


class WaterTank:
    def __init__(self, radius, height):
        self.radius = radius
        self.height = height

    def volume(self):
        return math.pi * (self.radius ** 2 * self.height)

    def surface_area(self):
        return 2 * math.pi * self.radius * (self.radius + self.height)

    def __str__(self):
        return f"Tank(radius={self.radius}, height={self.height})"

    def __eq__(self, other):
        return self.volume() == other.volume()

    def __lt__(self, other):
        return self.volume() < other.volume()


r1, h1 = [int(x) for x in input().split()]
r2, h2 = [int(x) for x in input().split()]

if r1 <= 0 or h1 <= 0 or r2 <= 0 or h2 <= 0:
    print("Error: dimensions must be positive")
else:
    tank1 = WaterTank(r1, h1)
    tank2 = WaterTank(r2, h2)

    print(tank1)
    print(tank2)
    print(f"{tank1.volume():.2f}")
    print(f"{tank2.surface_area():.2f}")

    if tank1 == tank2:
        print("equal")
    elif tank1 < tank2:
        print("smaller")
    else:
        print("bigger")
