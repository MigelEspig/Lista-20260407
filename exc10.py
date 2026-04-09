class transporte:
    def mover(self):
        print("Movendo lindamente")
class onibus(transporte):
    def mover(self):
        print("Onibus se movendo")

busao = onibus()
busao.mover()