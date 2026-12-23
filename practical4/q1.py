import numpy as np
import seaborn as sns

# Load Iris dataset
df = sns.load_dataset("iris")

# Convert sepal_length into NumPy array
sepal_array = np.array(df["sepal_length"])

# Display first five elements
print("First five elements:", sepal_array[:5])

# Display shape
print("Shape of array:", sepal_array.shape)