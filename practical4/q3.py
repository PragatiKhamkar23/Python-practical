import pandas as pd
import seaborn as sns

# Load Iris dataset
df = sns.load_dataset("iris")

# Select numerical columns
columns = ["sepal_length", "sepal_width",
           "petal_length", "petal_width"]

# a. Group dataset based on species
grouped_data = df.groupby("species")

# b. Calculate average of numerical columns
species_average = grouped_data[columns].mean()

print("Species-wise Average:")
print(species_average.round(3))

# c. Identify species with highest average petal length
highest_species = species_average["petal_length"].idxmax()

highest_value = species_average["petal_length"].max()

print("\nSpecies with highest average petal length:",
      highest_species)

print("Highest average petal length:",
      round(highest_value, 3))