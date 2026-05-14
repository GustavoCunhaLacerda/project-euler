"""
Project Euler CLI

CLI interativo para gerenciar, executar e analisar soluções do Project Euler.

Modos:
    - benchmark: executa um problema medindo tempo e pico de memória
    - info: exibe metadados e código-fonte de um problema
    - novo problema: cria o próximo arquivo de problema na pasta selecionada

Navegação:
    - Menus com setas (inquirer) para selecionar modo, pasta e problema
    - ".." volta ao nível anterior
    - Após execução: Enter volta, "r" reroda, "x"/Esc sai

Dependências:
    - inquirer (menus interativos)
    - readchar (captura de tecla sem Enter)

Uso:
    python cli.py
"""

import os, sys, time, tracemalloc, re, textwrap, warnings, inquirer, readchar
import requests
from bs4 import BeautifulSoup

warnings.filterwarnings('ignore', message='Unverified HTTPS request')

# Diretório raiz do projeto (onde este script está)
BASE = os.path.dirname(os.path.abspath(__file__))


def clear():
    """Limpa o terminal."""
    os.system('cls' if os.name == 'nt' else 'clear')


def get_folders():
    """Retorna lista ordenada de pastas de problemas no diretório base.
    Ignora pastas ocultas e __pycache__."""
    return sorted(
        d for d in os.listdir(BASE)
        if os.path.isdir(os.path.join(BASE, d))
        and not d.startswith('.')
        and d != '__pycache__'
    )


def get_problems(folder):
    """Retorna lista ordenada de arquivos problem*.py dentro de uma pasta."""
    path = os.path.join(BASE, folder)
    return sorted(f for f in os.listdir(path) if f.endswith('.py') and f.startswith('problem'))


def next_problem_number(folder):
    """Detecta o maior número de problema existente na pasta e retorna o próximo.
    Se a pasta estiver vazia, retorna 1."""
    problems = get_problems(folder)
    nums = [int(n) for f in problems for n in re.findall(r'\d+', f)]
    return max(nums) + 1 if nums else 1


def header(title):
    """Limpa a tela e exibe o header do CLI com o título da seção atual."""
    clear()
    print(f"╔{'═'*46}╗")
    print(f"║  Project Euler CLI — {title:<23} ║")
    print(f"╚{'═'*46}╝\n")


def run_benchmark(filepath, problem):
    """Executa um problema medindo tempo (perf_counter) e pico de memória (tracemalloc).

    Args:
        filepath: caminho absoluto do arquivo .py
        problem: nome do arquivo (para exibição no header)
    """
    header(f"Benchmark: {problem}")
    print("Executando...\n")
    tracemalloc.start()
    start = time.perf_counter()
    exec(compile(open(filepath).read(), filepath, 'exec'), {'__name__': '__main__'})
    elapsed = time.perf_counter() - start
    _, peak_mem = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    print(f"\n{'─'*40}")
    print(f"Tempo:    {elapsed:.6f}s")
    print(f"Memoria:  {peak_mem / 1024:.2f} KB")
    print(f"{'─'*40}")


def show_info(filepath, problem):
    """Exibe metadados (caminho, linhas, tamanho) e código-fonte de um problema.

    Args:
        filepath: caminho absoluto do arquivo .py
        problem: nome do arquivo (para exibição no header)
    """
    header(f"Info: {problem}")
    lines = open(filepath).readlines()
    print(f"Arquivo: {filepath}")
    print(f"Linhas:  {len(lines)}")
    print(f"Tamanho: {os.path.getsize(filepath)} bytes")
    print(f"\n{'─'*40}")
    print(''.join(lines))
    print(f"{'─'*40}")


def fetch_problem_description(num):
    """Faz scraping da descrição do problema no site do Project Euler.

    Args:
        num: número do problema

    Returns:
        Tupla (titulo, descricao) ou (None, None) se falhar
    """
    try:
        r = requests.get(f'https://projecteuler.net/problem={num}', verify=False, timeout=10)
        soup = BeautifulSoup(r.text, 'html.parser')
        title = soup.find('h2').get_text().strip()
        content = soup.find('div', class_='problem_content').get_text(separator='\n').strip()
        return title, content
    except Exception:
        return None, None


def create_problem(folder):
    """Cria o próximo arquivo de problema na pasta selecionada.
    Faz scraping do enunciado no Project Euler e inclui como docstring.

    Args:
        folder: nome da pasta onde criar o problema
    """
    num = next_problem_number(folder)
    filename = f"problem{num}.py"
    filepath = os.path.join(BASE, folder, filename)

    print(f"Buscando enunciado do problema {num}...")
    title, description = fetch_problem_description(num)

    with open(filepath, 'w', encoding='utf-8') as f:
        if title and description:
            f.write(f'"""\nProblem {num}: {title}\n\n{description}\n"""\n\n')
            print(f"Criado: {filename} ({title})")
        else:
            f.write(f'"""Problem {num}"""\n\n')
            print(f"Criado: {filename} (sem descricao - falha na conexao)")

    input("\nEnter para continuar...")


def main():
    """Loop principal do CLI.

    Fluxo de navegação:
        Menu (modo) -> Pasta -> Problema -> Execução
        Cada nível permite voltar com ".."
    """
    while True:
        header("Menu")
        mode = inquirer.list_input("Modo", choices=["benchmark", "info", "novo problema", "sair"])
        if mode == "sair":
            break

        # Seleção de pasta
        while True:
            header(f"Modo: {mode}")
            folders = get_folders()
            folder = inquirer.list_input("Pasta", choices=[".."] + folders)
            if folder == "..":
                break

            # Modo "novo problema" não precisa selecionar arquivo
            if mode == "novo problema":
                create_problem(folder)
                break

            # Seleção de problema
            while True:
                header(f"{mode} > {folder}")
                problems = get_problems(folder)
                problem = inquirer.list_input("Problema", choices=[".."] + problems)
                if problem == "..":
                    break

                filepath = os.path.join(BASE, folder, problem)

                # Loop de execução (permite rerodar com "r")
                while True:
                    try:
                        if mode == "benchmark":
                            run_benchmark(filepath, problem)
                        else:
                            show_info(filepath, problem)
                    except Exception as e:
                        # Captura erros do problema sem derrubar o CLI
                        print(f"\n[ERRO] {type(e).__name__}: {e}")

                    print("\n[Enter] voltar  [r] rerodar  [x] sair")
                    key = readchar.readkey()
                    if key == "r":
                        continue
                    elif key in ("x", "\x1b"):
                        sys.exit(0)
                    else:
                        break


if __name__ == '__main__':
    main()
