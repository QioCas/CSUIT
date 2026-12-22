import numpy as np
from scipy.stats import norm 
import matplotlib.pyplot as plt
def run():
    n = 1
    mu = 0
    std = 1
    X = np.random.normal(loc=mu, scale=std, size=(n, 1))
    T = (X - 0) / std * np.sqrt(n)
    T_obs = (X.mean()) / std * np.sqrt(n)
    cdf = norm.cdf(T_obs, loc=0, scale=1)
    p_value = 2 * min(cdf, 1 - cdf)
    
    return p_value

print(run())

if __name__ == '__main__':
    run()
    
    list_pvalue = []
    max_iter = 100
    for _ in range(max_iter):
        list_pvalue.append(run())
    plt.hist(list_pvalue, bins=10)
    plt.show()