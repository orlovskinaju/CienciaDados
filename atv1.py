import math
from collections import namedtuple
def ex1():
    nome = "Ana Julia"
    idade = 20
    altura =  1.68
    cidade = "Guarapuava"
    print(f"Nome: {nome}", f"Idade: {idade}", f"Altura: {altura}", f"Cidade: {cidade}")

def ex2():
    comidas = {"Pizza", "Hamburguer", "Sushi", "Lasanha", "Churrasco"}
    comidas.add("Macarrao")
    comidas.add("Salada")
    comidas.discard("Sushi")
    print(comidas)

def ex3():
    notas = [8.5, 7.0, 9.0, 6.5, 8.0]
    media = sum(notas) / len(notas)
    print(f"Media: {media}")
    print(f"maior nota: {max(notas)}")
    print(f"menor nota: {min(notas)}")

def ex4():
    ímpares = [x for x in range(1, 21) if x % 2 != 0]
    print(ímpares)

def ex5():
    nomes = { 
        "julia" : 99239248,
        "maria" : 99239248,
        "joão" : 99239248,}
    buscar = input("Digite um nome: ").lower()
    if buscar in nomes:
        print(f"O numero de {buscar} é: {nomes[buscar]}")
def ex6():
    Ponto = namedtuple("Ponto", ["x", "y"])
    p = Ponto(3, 7)
    r = Ponto(8, 2)
    print(math.dist(p, r))

def ex7():
    frase1 = "Obrigada pela ajuda, ela foi muito util, obrigada tambem pelo apoio, obrigada por tudo"
    palavras = frase1.split()
    contagem = {}
    for palavra in palavras:
        if palavra in contagem:
            contagem[palavra] += 1
        else:
            contagem[palavra] = 1
    ordenado = sorted(contagem.items(), key=lambda item: item[1], reverse=True)

def ex8():
    numeros = []
    for i in range(5):
        num = int(input("Digite um numero: "))
        numeros.append(num)
    media = sum(numeros) / len(numeros)
    print(f"MMedia: {media}", f"Maior numero: {max(numeros)}", f"Menor numero: {min(numeros)}")

def ex9():
    class Produto:
        def __init__(self, nome, preco, estoque):
            self.nome = nome
            self.preco = preco
            self.estoque = estoque

        def atualizar_estoque(self, quantidade):
            self.estoque += quantidade

        def vender(self, quantidade):
            if quantidade <= self.estoque:
                self.estoque -= quantidade
                print(f"Venda realizada: {quantidade} unidades de {self.nome}")
            else:
                print("Estoque insuficiente para realizar a venda.")

        def exibir_informacoes(self):
            print(f"Produto: {self.nome}, Preço: R${self.preco:.2f}, Estoque: {self.estoque} unidades")

    produto1 = Produto("Camiseta", 29.99, 100)
    produto1.atualizar_estoque(20)
    produto1.vender(30)
    produto1.exibir_informacoes()

def ex10():
    class Veiculo:
        def __init__(self, marca, modelo, ano):
            self.marca = marca
            self.modelo = modelo
            self.ano = ano

        def tipo_habilitacao(self):
            return "Carro" if isinstance(self, Carro) else "Moto"

    class Carro(Veiculo):
        def __init__(self, marca, modelo, ano, numero_portas):
            super().__init__(marca, modelo, ano)
            self.numero_portas = numero_portas

    class Moto(Veiculo):
        def __init__(self, marca, modelo, ano, tipo):
            super().__init__(marca, modelo, ano)
            self.tipo = tipo

    carro1 = Carro("Toyota", "Corolla", 2020, 4)
    moto1 = Moto("Honda", "CB500", 2019, "Esportiva")

    print(f"Veículo: {carro1.marca} {carro1.modelo}, Tipo de habilitação: {carro1.tipo_habilitacao()}")
    print(f"Veículo: {moto1.marca} {moto1.modelo}, Tipo de habilitação: {moto1.tipo_habilitacao()}")

if __name__ == "__main__":
    ex1()
    ex2()
    ex3()
    ex4()
    ex5()
    ex6()
    ex7()
    ex8()
    ex9()
    ex10()
      



