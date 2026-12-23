import numpy as np
def spread(values):
    # values: a list of numbers
    # return how spread out they are (0 if all the same)
    #variance is average squared deviation
    values = np.array(values)
    mean = np.mean(values)
    deviation = values-mean
    variance = np.sum(deviation**2)/len(deviation)
    return variance**(1/2)
