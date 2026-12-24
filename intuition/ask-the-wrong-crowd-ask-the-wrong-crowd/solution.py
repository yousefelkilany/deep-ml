import numpy as np
def estimate(ratings, asked_chances, wanted_chances):
    # ratings[i]: what the i-th person you asked said (1 to 10)
    # asked_chances[i]: how common their kind is in the crowd you asked
    # wanted_chances[i]: how common their kind is in the crowd you want
    # return the average rating you'd expect in the crowd you want
    ratings = np.array(ratings)
    asked_chances = np.array(asked_chances)
    wanted_chances = np.array(wanted_chances)
    chances = wanted_chances/asked_chances
    return (ratings @ chances)/len(ratings)
    # return np.average(wanted_chances)
