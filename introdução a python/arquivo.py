print("Bem-vindo ao jogo de adivinhação!")

numero_secreto = 42  # escolha aqui o número secreto
tentativas = 5

for tentativa in range(1, tentativas + 1):
    palpite = int(input(f"Tentativa {tentativa}/{tentativas}. Digite seu palpite: "))

    if palpite == numero_secreto:
        print("Parabéns! Você acertou!")
        break
    elif palpite > numero_secreto:
        print("Dica: o número secreto é menor.")
    else:
        print("Dica: o número secreto é maior.")

    if tentativa == tentativas:
        print(f"Você perdeu! O número correto era {numero_secreto}.")
