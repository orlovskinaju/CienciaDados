import numpy as np

def ex1_analise_vendas():
    vendas = np.random.randint(100, 501, 12)
    matriz = vendas.reshape(3,4)
    total_semana = matriz.sum(axis=1)
    media_dias = matriz.mean(axis=0)
    dias_acima_400 = np.sum(vendas > 400)
    print(vendas)
    print(matriz)
    print(total_semana)
    print(media_dias)
    print(dias_acima_400)

def ex2_array_0_9():
    arr = np.arange(10)
    print(arr)

def ex3_booleano():
    arr = np.ones((3,3), dtype=bool)
    print(arr)

def ex4_impares():
    arr = np.arange(10)
    impares = arr[arr % 2 == 1]
    print(impares)

def ex5_substituir_impares():
    arr = np.arange(10)
    arr[arr % 2 == 1] = -1
    print(arr)

def ex6_matriz_aleatoria():
    matriz = np.random.randint(1,101,(5,5))
    print(matriz)

def ex7_soma_coluna():
    matriz = np.random.randint(1,101,(5,5))
    soma = matriz.sum(axis=0)
    print(matriz)
    print(soma)

def ex8_max_linha():
    matriz = np.random.randint(1,101,(5,5))
    maximo = matriz.max(axis=1)
    print(matriz)
    print(maximo)

def ex9_broadcast():
    a = np.array([1,2,3,4,5])
    resultado = a + 2
    print(resultado)

def ex10_concat():
    a = np.array([1,2,3])
    b = np.array([4,5,6])
    c = np.concatenate((a,b))
    print(c)

def ex11_inverter():
    arr = np.array([10,20,30,40])
    invertido = arr[::-1]
    print(invertido)

def ex12_temperaturas():
    temp = np.array([22,24,21,23,25,20,22])
    media = temp.mean()
    dia_quente = temp.max()
    print(media)
    print(dia_quente)

def ex13_vendas_produto():
    vendas = np.random.randint(50,201,(3,4))
    total = vendas.sum(axis=1)
    print(vendas)
    print(total)

def ex14_pontuacoes():
    notas = np.array([75,88,92,65,70,80,95,60,85,78])
    print(notas.min())
    print(notas.max())

def ex15_sensor():
    dados = np.random.rand(20)
    filtrados = dados[dados > 0.7]
    print(dados)
    print(filtrados)

def ex16_acoes():
    precos = np.array([120.50,121.00,119.80,122.30,120.00])
    variacao = np.diff(precos) / precos[:-1] * 100
    print(variacao)

def ex17_identidade():
    identidade = np.eye(4)
    print(identidade)

def ex18_zeros_uns():
    zeros = np.zeros((3,3))
    uns = np.ones((2,5))
    print(zeros)
    print(uns)

def ex19_imagem():
    arr = np.random.rand(25)
    matriz = arr.reshape(5,5)
    print(matriz)

def ex20_pares():
    arr = np.arange(10)
    pares = arr[arr % 2 == 0]
    print(pares)

def ex21_cumsum():
    arr = np.array([1,2,3,4,5])
    print(np.cumsum(arr))

def ex22_unicos():
    arr = np.array([1,2,2,3,4,4,4,5])
    print(np.unique(arr))

def ex23_linspace():
    arr = np.linspace(0,10,5)
    print(arr)

def ex24_media_ponderada():
    notas = np.array([80,90,70])
    pesos = np.array([0.3,0.5,0.2])
    media = np.average(notas, weights=pesos)
    print(media)

def ex25_transpor():
    matriz = np.array([[2,3,4],[7,8,9]])
    print(matriz.T)

def ex26_inverter_linhas():
    matriz = np.arange(12).reshape(3,4)
    invertida = matriz[::-1]
    print(invertida)

def ex27_comparar():
    a = np.array([1,2,3])
    b = np.array([3,2,1])
    print(a == b)

def ex28_mascara():
    arr = np.random.randint(0,101,10)
    mascara = arr > 50
    print(arr)
    print(mascara)

def ex29_contar():
    arr = np.array([1,7,3,7,5,7])
    print(np.sum(arr == 7))

def ex30_arredondar():
    arr = np.array([1.23,2.78,3.50,4.11])
    print(np.round(arr))

def ex31_empilhar():
    a = np.array([1,2,3])
    b = np.array([4,5,6])
    matriz = np.vstack((a,b))
    print(matriz)

def main():
    ex1_analise_vendas()
    ex2_array_0_9()
    ex3_booleano()
    ex4_impares()
    ex5_substituir_impares()
    ex6_matriz_aleatoria()
    ex7_soma_coluna()
    ex8_max_linha()
    ex9_broadcast()
    ex10_concat()
    ex11_inverter()
    ex12_temperaturas()
    ex13_vendas_produto()
    ex14_pontuacoes()
    ex15_sensor()
    ex16_acoes()
    ex17_identidade()
    ex18_zeros_uns()
    ex19_imagem()
    ex20_pares()
    ex21_cumsum()
    ex22_unicos()
    ex23_linspace()
    ex24_media_ponderada()
    ex25_transpor()
    ex26_inverter_linhas()
    ex27_comparar()
    ex28_mascara()
    ex29_contar()
    ex30_arredondar()
    ex31_empilhar()

if __name__ == "__main__":
    main()