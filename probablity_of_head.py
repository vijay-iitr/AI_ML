import random
import matplotlib.pyplot as plt
import numpy as np

# Number of tosses
N = 100000

# Lists to store data
tosses = []
probabilities = []
heads_count = 0

# Simulate coin tosses
for i in range(1, N + 1):
    # Toss a coin (0 = Tails, 1 = Heads)
    toss = random.randint(0, 1)
    
    # Update heads count
    if toss == 1:
        heads_count += 1
    
    # Calculate probability of heads so far
    probability = heads_count / i
    
    # Store the data
    tosses.append(i)
    probabilities.append(probability)

# Create the plot
plt.figure(figsize=(16, 4))
# plt.plot(tosses, probabilities, linewidth=0.5)
# plt.scatter(tosses, probabilities, s=0.01, alpha=1, color='black', label='Simulated Probability')
plt.plot(tosses, probabilities, 'o', markersize=2, alpha=0.6)
plt.axhline(y=0.5, color='r', linestyle='--', label='Theoretical Probability (0.5)')
plt.xscale('log')
plt.xlabel('Number of Tosses (log scale)')
plt.ylabel('Probability of Heads')
plt.title('Probability of Getting Heads vs Number of Coin Tosses')
plt.grid(True, alpha=0.3)
plt.legend()
plt.ylim([0.2, 0.8])
plt.show()

# Print final statistics
print(f"Total tosses: {N}")
print(f"Total heads: {heads_count}")
print(f"Final probability: {probabilities[-1]:.4f}")