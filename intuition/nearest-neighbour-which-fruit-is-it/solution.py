import numpy as np
def classify(point, known_points, labels):
    # point: a new fruit, [size, redness]
    # known_points: fruits you already know, one [size, redness] each
    # labels: their names, e.g. "apple"
    # return the label of the known fruit it's most like
    low = np.sqrt((known_points[0][0] - point[0])**2 + (known_points[0][1] - point[1])**2)
    index = 0
    for i in range(len(known_points)):
        distance = np.sqrt((known_points[i][0] - point[0])**2 + (known_points[i][1] - point[1])**2)
        if distance <= low:
            low = distance
            index = i
    return labels[index]
