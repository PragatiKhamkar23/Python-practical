
# Assignment on NumPy, Pandas and Matplotlib
# Case Study: Iris Dataset Analysis

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Iris dataset
df = sns.load_dataset("iris")

print("Iris Dataset:")
print(df.head())


# Q1. Convert sepal_length into NumPy array

print("\n----- QUESTION 1 -----")

sepal_array = df["sepal_length"].to_numpy()

print("First five elements:", sepal_array[:5])
print("Shape of array:", sepal_array.shape)


# Q2. Pandas filtering operations

print("\n----- QUESTION 2 -----")

# a. Filter records
filtered_df = df[df["petal_length"] > 4.5]

# b. Display filtered records
print("Filtered Records:")
print(filtered_df.to_string())

# c. Count flowers belonging to each species
print("\nSpecies Count:")
print(filtered_df["species"].value_counts())


# Q3. Statistical measures using NumPy

print("\n----- QUESTION 3 -----")

columns = ["sepal_length", "sepal_width",
           "petal_length", "petal_width"]

data = df[columns].to_numpy()

mean = np.mean(data, axis=0)
median = np.median(data, axis=0)
std = np.std(data, axis=0)

summary = pd.DataFrame({
    "Mean": mean,
    "Median": median,
    "Standard Deviation": std
}, index=columns)

print("Statistical Summary:")
print(summary.round(4))


# Q3. Species-wise analysis using Pandas

print("\n----- SPECIES-WISE ANALYSIS -----")

# a. Group dataset by species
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


# Q4. Bar graph using Matplotlib

print("\n----- QUESTION 4 -----")

avg_petal_length = df.groupby("species")["petal_length"].mean()

plt.figure(figsize=(8, 5))

plt.bar(avg_petal_length.index,
        avg_petal_length.values,
        color=["pink", "skyblue", "purple"])

plt.title("Average Petal Length of Iris Species")
plt.xlabel("Species")
plt.ylabel("Average Petal Length (cm)")

plt.show()
