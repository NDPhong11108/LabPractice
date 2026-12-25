class Printer:
    def __init__(self, paper, ink, ink_per_page):
        self.paper = paper
        self.ink = ink
        self.ink_per_page = ink_per_page

    def can_print(self, pages):
        return pages <= self.pages_possible()

    def pages_possible(self):
        return min(self.paper, self.ink // self.ink_per_page)


data = input().split()
paper = int(data[0])
ink = int(data[1])
ink_per_page = int(data[2])
pages = int(data[3])
printer = Printer(paper, ink, ink_per_page)

print(printer.paper, printer.ink, printer.ink_per_page)
print(printer.can_print(pages))
print(printer.pages_possible())
