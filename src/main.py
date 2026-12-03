# Gestor de Academia
# Para rodar: python src/main.py

from services.gerenciador import Gerenciador


def escolher_plano(gerenciador):
    planos = gerenciador.get_planos()
    nomes = list(planos.keys())

    print("Planos disponiveis:")
    for i in range(len(nomes)):
        print(f"  {i + 1} - {planos[nomes[i]]}")

    while True:
        escolha = input("Escolha o numero do plano: ")
        if escolha.isdigit() and 1 <= int(escolha) <= len(nomes):
            return nomes[int(escolha) - 1]
        print("Opcao invalida, tente de novo.")


def main():
    gerenciador = Gerenciador()

    while True:
        print()
        print("===== GESTOR DE ACADEMIA =====")
        print("1 - Cadastrar aluno")
        print("2 - Listar alunos")
        print("3 - Registrar presenca de hoje")
        print("4 - Ver presencas de um aluno")
        print("5 - Ver alertas de vencimento")
        print("6 - Remover aluno")
        print("0 - Sair")
        opcao = input("Escolha: ").strip()

        if opcao == "1":
            nome = input("Nome: ").strip()
            email = input("E-mail: ").strip()
            if nome == "" or "@" not in email:
                print("Nome vazio ou e-mail invalido.")
                continue
            plano = escolher_plano(gerenciador)
            if gerenciador.cadastrar_aluno(nome, email, plano):
                print("Aluno cadastrado!")
            else:
                print("Ja existe um aluno com esse e-mail.")

        elif opcao == "2":
            alunos = gerenciador.get_alunos()
            if len(alunos) == 0:
                print("Nenhum aluno cadastrado.")
            for a in alunos:
                vencimento = a.data_vencimento().strftime("%d/%m/%Y")
                print(f"- {a.get_nome()} | {a.get_email()} | plano {a.get_plano().get_nome()} "
                      f"| vence em {vencimento} | {a.total_presencas()} presencas")

        elif opcao == "3":
            email = input("E-mail do aluno: ").strip()
            resultado = gerenciador.registrar_presenca(email)
            if resultado == "ok":
                print("Presenca registrada!")
            elif resultado == "repetida":
                print("Esse aluno ja marcou presenca hoje.")
            else:
                print("Aluno nao encontrado.")

        elif opcao == "4":
            email = input("E-mail do aluno: ").strip()
            aluno = gerenciador.buscar_aluno(email)
            if aluno is None:
                print("Aluno nao encontrado.")
            else:
                print(f"{aluno.get_nome()} - {aluno.total_presencas()} presencas")
                for dia in aluno.get_presencas():
                    print("  *", dia)

        elif opcao == "5":
            alertas = gerenciador.gerar_alertas()
            if len(alertas) == 0:
                print("Nenhum alerta, todas as matriculas estao em dia.")
            for alerta in alertas:
                print("!", alerta)

        elif opcao == "6":
            email = input("E-mail do aluno: ").strip()
            if gerenciador.remover_aluno(email):
                print("Aluno removido.")
            else:
                print("Aluno nao encontrado.")

        elif opcao == "0":
            print("Ate logo!")
            break

        else:
            print("Opcao invalida.")


main()
