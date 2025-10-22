import random

if __name__ == "__main__":
   
    controle = ["PEDRA", "PAPEL", "TESOURA"]

    player_pontuação = 0
    robo_pontuação = 0
    rodada = 1
    
    print("\n=== Iniciando o jogo pedra, papel e tesoura ! ===\n")
    print("=== Quem fizer três pontos primeiro vence ! ===")
    
    while True:
        
        if player_pontuação == 3:
            break
        
        if robo_pontuação == 3:
            break

        print(f"\n==Rodada {rodada}==\nEscolha : Pedra, papel ou tesoura ?")

        jogada_player = input("\nVocê: ")
        jogada_player = jogada_player.upper()

        if jogada_player not in controle:
            print("Jogada inválida, tente novamente !")
            continue
        
        jogada_robo = None        
        jogada_robo = random.choice(controle)
        print(f"Robo: {jogada_robo}")
        
        if jogada_player == "PEDRA" and jogada_robo == "TESOURA":
            player_pontuação += 1
            print(f"\nPonto para Você ! \n\nPontuação:\nVocê: {player_pontuação}\nRobo: {robo_pontuação}")

        elif jogada_player == "TESOURA" and jogada_robo == "PAPEL":
            player_pontuação += 1
            print(f"\nPonto para Você ! \n\nPontuação:\nVocê: {player_pontuação}\nRobo: {robo_pontuação}")
        
        elif jogada_player == "PAPEL" and jogada_robo == "PEDRA":
            player_pontuação += 1
            print(f"\nPonto para Você ! \n\nPontuação:\nVocê: {player_pontuação}\nRobo: {robo_pontuação}")

        elif jogada_player == jogada_robo :
            print(f"\nEmpate ! \n\nPontuação:\nVocê: {player_pontuação}\nRobo: {robo_pontuação}")
        
        else:
            robo_pontuação += 1
            print(f"\nPonto para o Robo ! \n\nPontuação:\nVocê: {player_pontuação}\nRobo: {robo_pontuação}")
        
        rodada += 1
    
    print(f"\nFinal de jogo ! \nPontuação:\nVocê: {player_pontuação}\nRobo: {robo_pontuação}\n")    