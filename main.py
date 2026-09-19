from math import floor
from random import randint, sample
from time import sleep

# MODULARIZAÇAO PENDENTE!!!

dice_sides_amount = 6  # 6 é o padrão
dice_hit_mult = 5.8 # Use 5.8 para aprox 96.67% de RTP com 1 escolha por aposta (player_choices_amount).

player_balance = 10000
player_choices = []
player_choices_amount = 1   # Escolhas por aposta! ex: player_choices_amount = 3. Escolhe 3 números por aposta.
player_bet = 1
player_win_streak = 0
player_lose_streak = 0
player_highest_win_streak = 0
player_highest_lose_streak = 0
player_highest_win_streak_ini_pos = 0
player_highest_win_streak_end_pos = 0
player_highest_lose_streak_ini_pos = 0
player_highest_lose_streak_end_pos = 0
player_highest_cash = player_balance
player_highest_bet = player_bet
player_sorus_bet = False    # Não implementado!
player_sorus_bet_rounds = 2
player_martingale_bet = False   # Não implementado!
player_martingale_bet_max = 5
player_stop_loss = {'ativo': False, 'stop':0}    # Quantidade em moeda. ex: player_stop_loss = 300. Se o saldo for menor que 300, o jogo termina. Não implementado!
player_take_profit = {'ativo': False, 'stop':0}  # Quantidade em vezes o saldo. ex: player_take_profit = 3. Se o saldo for 300, então o jogo terminará se o player atingir 900. Não implementado!

random_bet_active = False
random_bet_min_range = 1
random_bet_max_range = 10

game_min_bet = 1
games_counter = 0
games_won = 0
games_lost = 0
game_player_average_result = 0

if player_bet < game_min_bet:
    print(f'Você não pode apostar menos que {game_min_bet}!\n'
          f'Alterando para aposta mínima...')
    player_bet = game_min_bet
    sleep(2)

if random_bet_active:
    print(f'>>>>>> AVISO!!! A BET ALEATÓRIA ESTÁ ATIVA NOS VALORES DE {random_bet_min_range} a {random_bet_max_range}! <<<<<<')
    sleep(2)

if dice_sides_amount >= 2:
    theoretical_rtp = player_choices_amount * dice_hit_mult / dice_sides_amount * 100

    print(f'================================================================================\n'
          f'>>>>>>>>>> !!! O RTP teórico é de {theoretical_rtp:.2f}% !!! <<<<<<<<<<\n'
          f'================================================================================\n\n'
          f'Iniciando o jogo...\n')
    sleep(1)

    if theoretical_rtp < 85:
        print('Boa sorte. ', end='')
        sleep(2)
        print('Vai precisar!')

    else:
        print('Boa sorte!')
    sleep(2)

    while player_balance > game_min_bet:
        games_counter += 1

        if random_bet_active:
            player_bet = randint(random_bet_min_range, random_bet_max_range)
            if player_bet > player_balance:
                player_bet = randint(game_min_bet, floor(player_balance))

        player_balance -= player_bet

        dice_result = randint(1, dice_sides_amount)
        player_choices = sample(range(1, dice_sides_amount + 1), player_choices_amount)

        if dice_result in player_choices:
            player_balance += player_bet * dice_hit_mult
            games_won += 1
            player_lose_streak = 0
            player_win_streak += 1

        else:
            games_lost += 1
            player_win_streak = 0
            player_lose_streak += 1

        if player_highest_lose_streak < player_lose_streak:
            player_highest_lose_streak = player_lose_streak
            player_highest_lose_streak_ini_pos = games_counter - player_highest_lose_streak + 1

        if player_highest_win_streak < player_win_streak:
            player_highest_win_streak = player_win_streak
            player_highest_win_streak_ini_pos = games_counter - player_highest_win_streak + 1

        if player_balance > player_highest_cash:
            player_highest_cash = player_balance

        if player_bet > player_highest_bet:
            player_highest_bet = player_bet

        print(f'{games_counter}ª Jogada: '
              f'Jogador = {player_choices} | Dado = {dice_result} | Aposta = {player_bet} | Saldo = {player_balance:.2f}')

    game_player_average_result = player_balance / games_counter
    player_highest_win_streak_end_pos = player_highest_win_streak_ini_pos + player_highest_win_streak - 1
    player_highest_lose_streak_end_pos = player_highest_lose_streak_ini_pos + player_highest_lose_streak - 1

    if player_balance <= game_min_bet:
        game_player_average_result *= -1

    print(f'================================================================================\n'
          f'RELATÓRIO FINAL!\n'
          f'--------------------------------------------------------------------------------\n'
          f'Total de jogos: {games_counter}\n'
          f'Maior saldo: {player_highest_cash:.2f}\n'
          f'Maior aposta: {player_highest_bet}\n'
          f'Maior sequência de vitórias: {player_highest_win_streak}\n'
          f'Período da maior sequência de vitórias: Jogos de nº {player_highest_win_streak_ini_pos} a {player_highest_win_streak_end_pos}\n'
          f'Maior sequência de derrotas: {player_highest_lose_streak}\n'
          f'Período da maior sequência de derrotas: Jogos de nº {player_highest_lose_streak_ini_pos} a {player_highest_lose_streak_end_pos}\n'
          f'Jogos vencidos: {games_won}\n'
          f'Jogos perdidos: {games_lost}\n'
          f'Média por rodada: {game_player_average_result:.4f}\n'
          f'================================================================================')

else:
    print(f'O número de faces do dado deve ser maior ou igual a 2!\n'
          f'Você escolheu {dice_sides_amount}!')