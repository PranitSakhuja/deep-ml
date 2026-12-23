def final_grade(scores, weights):
    total = 0
    for i in range(len(scores)):
        total += scores[i] * weights[i]
    return total / sum(weights)