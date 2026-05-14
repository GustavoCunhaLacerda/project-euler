<div align="center">

# 🧮 Project Euler Solutions

[![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Project Euler](https://img.shields.io/badge/Project%20Euler-Challenges-4B8BBE?style=for-the-badge&logo=data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PHRleHQgeD0iNCIgeT0iMTgiIGZvbnQtc2l6ZT0iMTYiIGZpbGw9IndoaXRlIj7iiJE8L3RleHQ+PC9zdmc+&logoColor=white)](https://projecteuler.net/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](./LICENSE)

**Soluções elegantes e otimizadas para problemas de matemática computacional**

<br>

<img src="https://upload.wikimedia.org/wikipedia/commons/6/60/Leonhard_Euler_2.jpg" alt="Leonhard Euler" width="280" style="border-radius: 12px; box-shadow: 0 4px 20px rgba(0,0,0,0.4);"/>

<br>

*"Read Euler, read Euler, he is the master of us all."* — Laplace

---

[Sobre](#-sobre) •
[Estrutura](#-estrutura) •
[Como Executar](#-como-executar) •
[Progresso](#-progresso) •
[Licença](#-licença)

</div>

## 📖 Sobre

O [Project Euler](https://projecteuler.net/) é uma coleção de **900+ problemas desafiadores** de matemática e programação, nomeado em homenagem ao matemático [Leonhard Euler](https://pt.wikipedia.org/wiki/Leonhard_Euler).

Cada problema é projetado para ser resolvido com uma combinação de:

- 🧠 **Raciocínio matemático** — teoria dos números, combinatória, álgebra
- 💻 **Programação eficiente** — algoritmos otimizados, estruturas de dados
- 🔍 **Pensamento criativo** — encontrar padrões e atalhos elegantes

> *"Project Euler exists to encourage, challenge, and develop the skills and enjoyment of anyone with an interest in the fascinating world of mathematics."*

## 📁 Estrutura

```
project-euler/
│
├── 001-050/          # Problemas 1 a 50 (Fundamentos)
│   ├── problem001.py
│   ├── problem002.py
│   └── ...
│
├── 051-100/          # Problemas 51 a 100 (Intermediário)
├── 101-150/          # Problemas 101 a 150 (Avançado)
└── ...
```

Cada arquivo contém:
- Enunciado do problema como docstring
- Raciocínio matemático nos comentários
- Solução otimizada
- Tempo de execução

## 🚀 Como Executar

```bash
# Executar uma solução específica
python 001-050/problem001.py

# Executar todas as soluções de um bloco
for f in 001-050/*.py; do python "$f"; done
```

### Requisitos

- Python 3.12+
- Sem dependências externas (apenas stdlib)

## 🖥 CLI

O projeto inclui um CLI interativo para rodar e analisar os problemas.

```bash
pip install inquirer
python cli.py
```

### Funcionalidades

| Comando | Descrição |
|---------|-----------|
| **benchmark** | Executa o problema e mostra tempo + pico de memória |
| **info** | Mostra metadados e código-fonte do arquivo |
| **novo problema** | Detecta o próximo número na pasta e cria o arquivo |

### Navegação

- Menus interativos com setas para selecionar modo, pasta e problema
- `..` para voltar ao nível anterior
- Após execução: `Enter` volta, `r` reroda, `x`/`Esc` sai
- Erros de execução são capturados sem derrubar o CLI

---

## 📊 Progresso

| Bloco | Resolvidos | Dificuldade |
|:-----:|:----------:|:-----------:|
| 001–050 | ![](https://img.shields.io/badge/0%2F50-red?style=flat-square) | ⭐ |
| 051–100 | ![](https://img.shields.io/badge/0%2F50-red?style=flat-square) | ⭐⭐ |
| 101–150 | ![](https://img.shields.io/badge/0%2F50-red?style=flat-square) | ⭐⭐⭐ |

**Total: 0 / 900+** problemas resolvidos

## 📐 Regras Pessoais

| Regra | Descrição |
|:-----:|-----------|
| 🐍 | **100% Python** — sem exceções |
| 🚫 | **Sem consultar soluções** — apenas hints após 1h+ travado |
| 📝 | **Documentar o raciocínio** — comentários explicando a matemática |
| ⚡ | **Performance** — cada solução deve rodar em < 60 segundos |
| 🎯 | **Clareza** — código legível acima de code golf |

## 🧩 Exemplo de Solução

```python
"""
Problem 1: Multiples of 3 or 5
Find the sum of all the multiples of 3 or 5 below 1000.
"""

def solve():
    # Usando inclusão-exclusão:
    # S(3) + S(5) - S(15), onde S(k) = k * n * (n+1) / 2
    def sum_multiples(k, limit):
        n = (limit - 1) // k
        return k * n * (n + 1) // 2

    return sum_multiples(3, 1000) + sum_multiples(5, 1000) - sum_multiples(15, 1000)

if __name__ == "__main__":
    print(f"Answer: {solve()}")
```

## 📚 Recursos Úteis

- [Project Euler](https://projecteuler.net/) — Site oficial
- [OEIS](https://oeis.org/) — Enciclopédia de sequências inteiras
- [Wolfram MathWorld](https://mathworld.wolfram.com/) — Referência matemática
- [Python Docs](https://docs.python.org/3/) — Documentação oficial

## 👤 Autor

<div align="center">

**Gustavo Cunha Lacerda**

[![GitHub](https://img.shields.io/badge/GitHub-GustavoCunhaLacerda-181717?style=for-the-badge&logo=github)](https://github.com/GustavoCunhaLacerda)

</div>

## 📄 Licença

Este projeto está licenciado sob a **MIT License** — veja o arquivo [LICENSE](./LICENSE) para detalhes.

---

<div align="center">

*"The mathematician does not study pure mathematics because it is useful; he studies it because he delights in it, and he delights in it because it is beautiful."*
— Henri Poincaré

<img src="https://upload.wikimedia.org/wikipedia/commons/thumb/d/d4/Leonhard_Euler_by_Handmann.png/220px-Leonhard_Euler_by_Handmann.png" alt="Euler" width="80"/>

</div>
