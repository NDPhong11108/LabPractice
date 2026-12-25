class Interval:
    def __init__(self, low, high):
        self.low = low
        self.high = high

    def display(self):
        return f"[{self.low}, {self.high}]"

    def add(self, other):
        return Interval(self.low + other.low, self.high + other.high)

    def subtract(self, other):
        return Interval(self.low - other.high, self.high - other.low)

    def multiply(self, other):
        products = [self.low * other.low, self.low * other.high,
                    self.high * other.low, self.high * other.high]
        return Interval(min(products), max(products))

    def intersect(self, other):
        low = max(self.low, other.low)
        high = min(self.high, other.high)
        if low > high:
            return None
        return Interval(low, high)

    def width(self):
        return self.high - self.low


a, b = [int(x) for x in input().split()]
c, d = [int(x) for x in input().split()]
first = Interval(a, b)
second = Interval(c, d)

print(first.add(second).display())
print(first.subtract(second).display())

product = first.multiply(second)
print(product.display())

common = first.intersect(second)
if common is None:
    print("empty")
else:
    print(common.display())

print(product.width())
