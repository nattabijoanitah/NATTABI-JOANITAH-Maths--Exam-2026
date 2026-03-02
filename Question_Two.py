import numpy as np

#  a) Generating the  1000 samples from Poisson distribution with the average of 5
# average / lam = 5 #verage of customers per day 
samples = np.random.poisson(lam=5, size=1000)

# b) Calculating the  mean and variance  of the generated samples .
mean_value = np.mean(samples)   
variance_value = np.var(samples)

# getting the output of mean and variance .
print("Mean of generated  samples:", mean_value)
print("Variance of  generated samples:", variance_value)

#  c)Ploting the  histogram inoder to visualise the distribution.
import matplotlib.pyplot as plt 
samples = np.random.poisson(lam=5, size=1000)
plt.hist(samples)
plt.title("Histogram of Poisson Samples (λ=5, n=1000) to visualise the distribution.")
plt.xlabel("Number of customers per day")
plt.ylabel("Frequency")
plt.show()