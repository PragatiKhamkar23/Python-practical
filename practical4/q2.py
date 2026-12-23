import pandas as pd
import seaborn as sns

# Load Iris dataset
df = sns.load_dataset("iris")

# a. Filter records where petal_length > 4.5
filtered_df = df[df["petal_length"] > 4.5]

# b. Display filtered records
print("Filtered Records:")
print(filtered_df.to_string())

# c. Count flowers belonging to each species
species_count = filtered_df["species"].value_counts()

print("\nSpecies Count:")
print(species_count)

print("\nTotal Filtered Records:", len(filtered_df))