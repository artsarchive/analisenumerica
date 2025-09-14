import numpy as np
import matplotlib.pyplot as plt
import os

def bisseccao(f, a, b, tol, max_iter):
    """
    Implementa o método da bissecção para encontrar a raiz de uma função.

    Args:
        f (function): A função para a qual a raiz será encontrada.
        a (float): O limite inferior do intervalo.
        b (float): O limite superior do intervalo.
        tol (float): A tolerância para o critério de parada.
        max_iter (int): O número máximo de iterações.

    Returns:
        tuple: Uma tupla contendo a raiz aproximada (float) e o histórico
               das iterações (list of dicts). Retorna (None, historico) se
               o método falhar.
    """

    if f(a) * f(b) >= 0:
        print("Erro: A função não tem sinais opostos nos pontos a e b.")
        print(f"f(a) = {f(a):.4f}, f(b) = {f(b):.4f}")
        return None, []

    historico = []
    iteracao = 0

    while (b - a) / 2.0 > tol and iteracao < max_iter:
        m = a + (b - a) / 2.0  

        f_m = f(m)

        historico.append({
            'iteracao': iteracao + 1,
            'a': a,
            'b': b,
            'm': m,
            'f(m)': f_m,
            'erro': (b - a) / 2.0
        })

        if f_m == 0:
            return m, historico
        elif f(a) * f_m < 0:
            b = m
        else:
            a = m
        
        iteracao += 1

    raiz_aproximada = a + (b - a) / 2.0
    return raiz_aproximada, historico

def ler_arquivo_entrada(nome_arquivo="entrada.txt"):
    """
    Lê os parâmetros de entrada de um arquivo .txt.
    O arquivo deve conter: funcao, intervalo, tolerancia, max_iteracoes.
    """
    try:
        with open(nome_arquivo, 'r', encoding='utf-8') as f:
            linhas = f.readlines()
        
        parametros = {}
        for linha in linhas:
            chave, valor = linha.strip().split(':', 1)
            parametros[chave.strip()] = valor.strip()

        func_str = parametros['funcao']
        safe_dict = {
            'x': np.linspace(0,1,1), 
            'np': np,
            'sin': np.sin, 'cos': np.cos, 'tan': np.tan,
            'exp': np.exp, 'log': np.log, 'log10': np.log10,
            'sqrt': np.sqrt, 'pi': np.pi
        }
        funcao = lambda x: eval(func_str, {"__builtins__": {}}, {**safe_dict, 'x': x})

        # Extrai e converte os outros parâmetros
        a, b = map(float, parametros['intervalo'].split(','))
        tolerancia = float(parametros['tolerancia'])
        max_iteracoes = int(parametros['max_iteracoes'])

        return funcao, func_str, a, b, tolerancia, max_iteracoes

    except FileNotFoundError:
        print(f"Erro: Arquivo de entrada '{nome_arquivo}' não encontrado.")
        return None, None, None, None, None, None
    except Exception as e:
        print(f"Erro ao ler ou processar o arquivo de entrada: {e}")
        return None, None, None, None, None, None

def escrever_arquivo_saida(nome_arquivo, raiz, historico):
    """
    Escreve os resultados detalhados em um arquivo de saída .txt.
    """
    with open(nome_arquivo, 'w', encoding='utf-8') as f:
        f.write("### Análise do Método da Bissecção ###\n\n")
        
        if raiz is not None:
            f.write(f"Raiz encontrada: {raiz:.10f}\n")
            f.write(f"Número de iterações: {len(historico)}\n\n")
        else:
            f.write("Não foi possível encontrar a raiz com os parâmetros fornecidos.\n\n")
        
        f.write("-" * 80 + "\n")
        f.write(f"{'Iteração':<10} | {'a':<15} | {'b':<15} | {'m':<15} | {'f(m)':<15} | {'Erro':<15}\n")
        f.write("-" * 80 + "\n")

        for item in historico:
            f.write(
                f"{item['iteracao']:<10} | "
                f"{item['a']:<15.8f} | "
                f"{item['b']:<15.8f} | "
                f"{item['m']:<15.8f} | "
                f"{item['f(m)']:<15.8f} | "
                f"{item['erro']:<15.8f}\n"
            )
        f.write("-" * 80 + "\n")
    print(f"Resultados detalhados foram salvos em '{nome_arquivo}'.")

def plotar_analise_grafica(f, func_str, a_inicial, b_inicial, historico, raiz):
    """
    Gera e exibe um gráfico que visualiza o funcionamento do método.
    """
    if not historico:
        print("Não há dados para plotar.")
        return

    x = np.linspace(a_inicial - 0.5, b_inicial + 0.5, 400)
    y = f(x)

    plt.style.use('seaborn-v0_8-whitegrid')
    fig, ax = plt.subplots(figsize=(12, 8))

    ax.plot(x, y, 'b-', label=f'$f(x) = {func_str.replace("**", "^")}$', linewidth=2)
    
    ax.axhline(0, color='black', linewidth=0.75)

    num_iter = len(historico)
    for i, item in enumerate(historico):
        alpha = 0.2 + 0.8 * (i / num_iter)
        ax.plot([item['a'], item['b']], [0, 0], color='gray', alpha=alpha/2, linewidth=10)
        ax.plot(item['m'], 0, 'o', color='red', alpha=alpha, markersize=5, label=f'm_{i+1}' if i < 3 else "")

    if raiz is not None:
        ax.plot(raiz, f(raiz), 'r*', markersize=15, label=f'Raiz Aproximada ≈ {raiz:.5f}')

    ax.set_title("Análise Gráfica do Método da Bissecção", fontsize=16)
    ax.set_xlabel("x", fontsize=12)
    ax.set_ylabel("f(x)", fontsize=12)
    
    handles, labels = ax.get_legend_handles_labels()
    unique_labels = dict(zip(labels, handles))
    ax.legend(unique_labels.values(), unique_labels.keys())
    
    ax.grid(True)
    plt.show()

if __name__ == "__main__":
    diretorio_script = os.path.dirname(os.path.abspath(__file__))

    ARQUIVO_ENTRADA = os.path.join(diretorio_script, "entrada.txt")
    ARQUIVO_SAIDA = os.path.join(diretorio_script, "saida.txt")
    
    params = ler_arquivo_entrada(ARQUIVO_ENTRADA)
    if all(p is not None for p in params):
        funcao, func_str, a, b, tol, max_iter = params
        
        print(f"Analisando a função: f(x) = {func_str}")
        print(f"Intervalo: [{a}, {b}], Tolerância: {tol}, Máx. Iterações: {max_iter}\n")

        raiz, historico = bisseccao(funcao, a, b, tol, max_iter)

        escrever_arquivo_saida(ARQUIVO_SAIDA, raiz, historico)

        if raiz is not None:
            print("Gerando gráfico da análise...")
            plotar_analise_grafica(funcao, func_str, a, b, historico, raiz)
        else:
            print("\nNão foi possível gerar o gráfico, pois a raiz não foi encontrada.")

    params = ler_arquivo_entrada(ARQUIVO_ENTRADA)
    if all(p is not None for p in params):
        funcao, func_str, a, b, tol, max_iter = params
        
        print(f"Analisando a função: f(x) = {func_str}")
        print(f"Intervalo: [{a}, {b}], Tolerância: {tol}, Máx. Iterações: {max_iter}\n")

        raiz, historico = bisseccao(funcao, a, b, tol, max_iter)

        escrever_arquivo_saida(ARQUIVO_SAIDA, raiz, historico)

        if raiz is not None:
            print("Gerando gráfico da análise...")
            plotar_analise_grafica(funcao, func_str, a, b, historico, raiz)
        else:
            print("\nNão foi possível gerar o gráfico, pois a raiz não foi encontrada.")