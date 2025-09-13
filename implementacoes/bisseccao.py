import matplotlib.pyplot as plt
import numpy as np

def bisseccao(f, a, b, tol = 1e - 6, max_iter = 100):
    """ 
    Vamos implementar o método da bissecção para encontrar raízes de funções. 

    Os parâmetros utilizados são: 
    f: função para a qual se busca a raiz 
    a, b: extremos do intervalo [a, b] onde f(a) x f(b) < 0
    tol: tolerância para o critério de parada
    max_iter: número máximo de iterações permitidas

    Retorna: 
    raiz: aproximação da raiz
    iteracoes: número de iterações realizadas
    historico: lista com o histórico de aproximações
    """

    # primeiro, verifica-se se o intervalo é válido
    if f(a) * f(b) >= 0: 
        raise ValueError("A função deve ter sinais opostos em a e b.")

    historico = []
    iteracao = 0

    for i in range(max_iter): 
        # calculando o ponto médio
        x_medio = (a + b) / 2 
        historico.append(x_medio)
        iteracao += 1

        # verificando se encontrou a raiz exata
        if abs(f(x_medio)) < tol: 
            return x_medio, iteracao, historico
        
        # determinando em qual subintervalo a raiz está
        if f(a) * f(x_medio) < 0: 
            b = x_medio # indica que a raiz está em [a, x_medio]
        else:
            a = x_medio # indica que a raiz está em [x_medio, b]

        # verificando a convergencia pelo tamanho do intervalo
        if (b - a) < tol: 
            return x_medio, iteracao, historico
        
    raise ValueError(f'Método não convergiu após {max_iter} iterações.')

# fazendo um exemplo de uso
def exemplo_funcao(x): 
    """ f(x) = x³ - 2x - 5 """
    return x**3 - 2*x - 5

# testando o método
if __name__ == "__main__":
    try: 
        # definindo intervalo onde tem mudança de sinal
        a, b = 2, 3 

        raiz, iteracoes, historico = bisseccao(exemplo_funcao, a, b)

        print(f'Raiz encontrada: {raiz:.6f}')
        print(f'Número de iterações: {iteracoes}')
        print(f'Valor da função na raiz: {exemplo_funcao(raiz):.2e}')
        
        for i, x in enumerate(historico, 1): 
            print(f'Iteração {i}: {x:.6f}')

    except ValueError as e: 
        print(f'Erro: {e}')


