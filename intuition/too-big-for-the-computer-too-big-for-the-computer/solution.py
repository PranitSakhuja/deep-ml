
import numpy as np
def chances(scores):
    # scores: one number per option, can be huge or very negative
    # return one chance per option, adding up to 1
    def softmax(z):
        exp_z = np.exp(z - np.max(z))
        return exp_z / exp_z.sum()
    return softmax(scores)
