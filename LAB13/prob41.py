class Printer:
    def __init__(self, paper, ink, ink_per_page):
        self.paper = paper
        self.ink = ink
        self.ink_per_page = ink_per_page

    def can_print(self, pages):
        return pages <= self.pages_possible()

    def pages_possible(self):
        return min(self.paper, self.ink // self.ink_per_page)


paper, ink, ink_per_page, pages = [int(x) for x in input().split()]
printer = Printer(paper, ink, ink_per_page)

print(printer.paper, printer.ink, printer.ink_per_page)
print(printer.can_print(pages))
print(printer.pages_possible())
