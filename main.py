# Lista global para armazenar as tarefas. Usamos uma lista para manter a ordem de inserção.
lista_de_tarefas = []

def adicionar_tarefa():
    """Permite ao usuário adicionar uma nova tarefa à lista."""
    nova_tarefa = input("Digite a nova tarefa: ")
    lista_de_tarefas.append(nova_tarefa)
    print(f'Tarefa "{nova_tarefa}" adicionada com sucesso!')

def visualizar_tarefas():
    """Exibe todas as tarefas da lista."""
    print("\n--- SUAS TAREFAS ---")
    if not lista_de_tarefas:
        print("Nenhuma tarefa para exibir.")
    else:
        # Percorre a lista com enumerate para obter o índice e o valor
        for i, tarefa in enumerate(lista_de_tarefas):
            print(f'{i + 1}. {tarefa}')
    print("--------------------")

def remover_tarefa():
    """Permite ao usuário remover uma tarefa da lista pelo seu número."""
    visualizar_tarefas()  # Primeiro, exibe a lista para o usuário
    if not lista_de_tarefas:
        return print("Não há tarefas para remover.") # Sai da função se não houver tarefas
    try:
        # Pede ao usuário o número da tarefa a ser removida
        num_tarefa = int(input("Digite o número da tarefa que deseja remover: "))
        
        # O usuário vê os números de 1 a N, mas o índice da lista é de 0 a N-1
        # Por isso, subtraímos 1
        indice_a_remover = num_tarefa - 1

        if 0 <= indice_a_remover < len(lista_de_tarefas):
            # Remove a tarefa pelo índice
            tarefa_removida = lista_de_tarefas.pop(indice_a_remover)
            print(f'Tarefa "{tarefa_removida}" removida com sucesso!')
        else:
            print("Número de tarefa inválido. Por favor, tente novamente.")
    except ValueError:
        # Captura o erro se o usuário digitar algo que não é um número
        print("Entrada inválida. Por favor, digite um número.")

def main():
    """Função principal que gerencia o fluxo do programa."""
    while True:
        print("\n--- MENU PRINCIPAL ---")
        print("1. Adicionar tarefa")
        print("2. Visualizar tarefas")
        print("3. Remover tarefa")
        print("4. Sair")
        
        escolha = input("Escolha uma opção (1-4): ")

        if escolha == '1':
            adicionar_tarefa()
        elif escolha == '2':
            visualizar_tarefas()
        elif escolha == '3':
            remover_tarefa()
        elif escolha == '4':
            print("Saindo do programa. Até logo!")
            break  # Interrompe o loop 'while' p1ara encerrar o programa
        else:
            print("Opção inválida. Por favor, escolha um número de 1 a 4.")

# Ponto de entrada do programa, garantindo que o código rode apenas se for o arquivo principal
if __name__ == "__main__":
    main()