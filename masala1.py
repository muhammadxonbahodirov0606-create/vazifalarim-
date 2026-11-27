
class Murabiy:
    def __init__(self, ism, sport):
        self.ism = ism
        self.sport = sport

    def malumot(self):
        return f"{self.ism} — {self.sport}"


murabiy1 = Murabiy("Pep Guardiola", "Futbol")
murabiy2 = Murabiy("Gennadiy Golovkin", "Boks")
murabiy3 = Murabiy("fedrico Valverde", "Futbol")

print(murabiy1.malumot())
print(murabiy2.malumot())
print(murabiy3.malumot())
