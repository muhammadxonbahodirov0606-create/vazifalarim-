
class Murabiy:
    def __init__(self, ism, sport):
        self.ism = ism
        self.sport = sport

    def malumot(self):
        return f"{self.ism} ({self.sport})"


class Sportchi:
    def __init__(self, ism, yosh, murabiy):
        self.ism = ism
        self.yosh = yosh
        self.murabiy = murabiy

    def malumot(self):
        return f"{self.ism} ({self.yosh} yosh) — murabiy: {self.murabiy.malumot()}"

    def saqlash(self):
        with open("sportchilar.txt", "a", encoding="utf-8") as fayl:
            fayl.write(self.malumot() + "\n")


murabiy1 = Murabiy("Pep Guardiola", "Futbol")

sportchi1 = Sportchi("Mbappe", 25, murabiy1)

print(sportchi1.malumot())
sportchi1.saqlash()
