def effect(paths):
    # paths: every route from the input to the output,
    #        each a list of its stages' rates, in order
    # return how much the output moves per 1 unit of nudge at the input
    sum = 0
    for i in range(len(paths)):
        product = 1
        for j in range(len(paths[i])):
            product *= paths[i][j]
        sum += product
    return sum
