import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load Iris dataset
df = sns.load_dataset("iris")

# a. Calculate average petal length for each species
avg_petal_length = df.groupby("species")["petal_length"].mean()

# b. Create bar graph
plt.figure(figsize=(8, 5))

# c. Use different colours for each species
plt.bar(avg_petal_length.index,
        avg_petal_length.values,
        color=["pink", "skyblue", "purple"])

# d. Add title and axis labels
plt.title("Average Petal Length of Iris Species")
plt.xlabel("Species")
plt.ylabel("Average Petal Length (cm)")

# Save graph as an image
plt.savefig("iris_bar_graph.png")

# Display graph
plt.show()