class animal:
    def comer(self):
        print("comendo")
class gato(animal):
    def comer(self):
        print("comendo ração")

bichoQualquer = animal()
gatoQualquer = gato()

bichoQualquer.comer()
gatoQualquer.comer()