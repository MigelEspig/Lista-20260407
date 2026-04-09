class dispositivo:
    def ligar(self):
        print("Ligando dispositivo")

class celular(dispositivo):
    def tirar_foto(self):
        print("Tirando foto")

celularQualquer = celular()

celularQualquer.ligar()
celularQualquer.tirar_foto()