import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm


def generate_data(n, p, true_beta):
    X = np.random.normal(loc=0, scale=1, size=(n, p))
    true_beta = np.reshape(true_beta, (p, 1))

    noise = np.random.normal(loc=0, scale=1, size=(n, 1))

    y = np.dot(X, true_beta) + noise

    return X, y

def run():

    n = 100
    p = 1
    true_beta = [0.0]

    X, y = generate_data(n, p, true_beta)

    # Your code for estimating the coefficient beta
    
    # Your code for computing the test statistic

    # Your code for computing the p-value


    return p_value


if __name__ == '__main__':


    # Task 1: Compute and print the p-value for a single run.

    # Task 2: Write code to compute the false positive rate and verify that it is controlled at the significance level alpha

    # Task 3: Plot the distribution of p-values and verify that they follow a uniform distribution.





