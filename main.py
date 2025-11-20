"""
Future at Work - Sistema de Orientação de Carreiras
Ponto de entrada principal da aplicação.

Desenvolvido para o desafio Global Solution 2025.2
Curso: Ciência da Computação - 1º ano
Disciplina: Pensamento Computacional e Automação com Python
Professor: Alexandre Russi Jr.
"""

from interface import InterfaceCLI


def main():
    """
    Função principal que inicia o sistema Future at Work.
    """
    try:
        interface = InterfaceCLI()
        interface.executar()
    except Exception as e:
        print(f"\nErro crítico na execução do sistema: {e}")
        print("Por favor, verifique a instalação e tente novamente.")


if __name__ == "__main__":
    main()
