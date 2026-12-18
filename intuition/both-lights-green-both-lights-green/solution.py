import numpy as np
def chance_both(log):
    # log: a list of days, each [first_green, second_green]: 1 if that light was green that day, 0 if not
    # return the chance that both lights are green on a day
    log = np.array(log)
    count = 0
    for i in range(0, len(log)):
        if log[i][0] == log[i][1] == 1:
            count+=1
    return count/len(log)
    


