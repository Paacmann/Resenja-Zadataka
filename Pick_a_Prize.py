import random


# A)
def single_game(num_options, award_values, award_values_prob, prob_bonus):
    # Prvo na slucajan nacin generisimo sve "credit-karte" unapred , da ne bismo to posle
    # svakog poteza radili , na ovaj nacin dobijamo efikasniji program , brzi pristup 
    credits = random.choices(award_values, weights=award_values_prob, k=num_options-1)
    
    # Na slucajan nacin biramo indeks za collect opciju i ubacujemo u izmesane karte 
    collect_index = random.randint(0, num_options-1)
    game_cards = credits[:collect_index] + ['collect'] + credits[collect_index:]
    
    revealed_count = 0
    credit_amount = 0
    i = 0
    
    while i < num_options:
        card = game_cards[i]
        i += 1
        
        if card == 'collect':
            return (revealed_count, credit_amount)
        
    
        credit_amount += card
        revealed_count += 1
        
        # Bonus slucaj 
        if i < num_options - 1:
            if random.random() < prob_bonus:
                # otkriva se jos jedna "karta" (moze biti collect ili credit) 
                bonus_card = game_cards[i]
                i += 1
                if bonus_card != 'collect':
                    credit_amount += bonus_card
                    revealed_count += 1
                else:
                    return (revealed_count, credit_amount)



# B)
# simulacija jedne igre

def simulate(num_games , num_options , award_values , award_values_prob , prob_bonus):
    revealed_game = 0
    credit_game = 0

    for _ in range(num_games):
        (revealed,credit) = single_game(num_options,award_values,award_values_prob,prob_bonus)
        revealed_game += revealed
        credit_game += credit

    return (revealed_game / num_games , credit_game / num_games)


# ispis za primer:
# num_options = 15 , award_values = [10,20,50,100] , award_values_prob = [0.5,0.25,0.2,0.05] , prob_bonus = 0.5


print("Simulation of 100000 games : " + str(simulate(100000,15,[10,20,50,100],[0.5,0.25,0.2,0.05],0.5)))
    


# C)


# Ovde koristimo lanac Markova 
def calculation(num_options, award_values, award_values_prob, prob_bonus):
    
    # mi - ocekivanje jednog credit-a
    mi = sum(value * prob for value , prob in zip(award_values, award_values_prob))
    
    # E[n] = očekivanje buduće nagrade ako smo otkrili n credit-a
    E = [0.0] * (num_options + 2)
    
    # idemo unazad
    for n in reversed(range(num_options)):
        credits_left = num_options - n
        
        if credits_left == 1:
            # ostao je samo collect nemam nikakv dobitak
            E[n] = 0
            continue
        
        prob_collect = 1 / credits_left
        prob_credit = 1 - prob_collect
        
        # bonus je moguć samo ako su posle izvlacenja ostale bar 2 opcije
        bonus_possible = credits_left >= 3
        
        if bonus_possible:            
            
            prob_bonus_collect = 1 / (credits_left - 1)
            prob_bonus_credit = 1 - prob_bonus_collect
            
            # očekivanje kada otkrijemo credit
            
            E_credit = mi + prob_bonus * (
                prob_bonus_credit * (mi + E[n + 2]) + 
                prob_bonus_collect * 0
            ) + (1 - prob_bonus) * E[n + 1]
            
            E[n] = prob_credit * E_credit 
        else:

            E[n] = prob_credit * (mi + E[n + 1])

    return E[0]

print("Calculation : " + str(calculation(15,[10,20,50,100],[0.5,0.25,0.2,0.05],0.5)))
