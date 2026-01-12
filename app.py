from modelos.restaurante import Restaurante


restaurante_italiano = Restaurante('Il Pizzaiola', 'Italiana')
restaurante_frances = Restaurante('lescargot', 'Francesa')
restaurante_mexicano = Restaurante('La Tortilla', 'Mexicana')

restaurante_italiano.receber_avaliacao('Gab', 7)
restaurante_italiano.receber_avaliacao('Ala', 3)
restaurante_italiano.receber_avaliacao('Val', 9)

restaurante_mexicano.alternar_estado()


def main():
    Restaurante.listar_restaurantes()

if __name__ == '__main__':
    main()





