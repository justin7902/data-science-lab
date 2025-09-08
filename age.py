import random
import matplotlib.pyplot as plt


ages= [random.randint(10,80) for _ in range(10)]
plt.figure(figsize=(10,5))
plt.hist(ages,bins=range(10,85,5), edgecolor="black")
plt.title("Age Distribution")
plt.xlabel("Ages")
plt.ylabel('Frequency')
plt.xticks(range(10,85,5))
plt.show()
