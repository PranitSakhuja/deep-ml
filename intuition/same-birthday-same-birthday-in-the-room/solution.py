def chance_shared(people, days):
    if people > days:
        return 1.0

    probability = 1.0

    for i in range(people):
        probability *= (days - i) / days

    return 1 - probability
