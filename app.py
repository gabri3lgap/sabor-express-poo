from modelos.restaurante import Restaurante
from modelos.cardapio.bebida import Bebida
from modelos.cardapio.prato import Prato

restaurante_italiano = Restaurante('Il Pizzaiola', 'Italiana')
prato_mozzarella = Prato('Pizza de mozzarella', 35.00, 'A melhor pizza de mozzarella de toda Milano!')
bebida_refri = Bebida('Refri de cola', 5.00, 'Uma bebida refrescante para alegrar seu dia!')


def main():
    print(prato_mozzarella)
    print(bebida_refri)

if __name__ == '__main__':
    main()





