from modelos.restaurante import Restaurante
from modelos.cardapio.bebida import Bebida
from modelos.cardapio.prato import Prato

restaurante_italiano = Restaurante('Il Pizzaiola', 'Italiana')


prato_mozzarella = Prato('Pizza de mozzarella', 35.00, 'A melhor pizza de mozzarella de toda Milano!')
prato_mozzarella.aplicar_desconto()

bebida_refri = Bebida('Refri de cola', 5.00, 'Uma bebida refrescante para alegrar seu dia!')
bebida_refri.aplicar_desconto()

restaurante_italiano.adicionar_no_cardapio(bebida_refri)
restaurante_italiano.adicionar_no_cardapio(prato_mozzarella)


def main():
    restaurante_italiano.exibir_cardapio

if __name__ == '__main__':
    main()





