import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

#load the dataset
df = pd.read_csv("Iris.csv")

#print the first 5 rows of the dataset

data = df.head()
print("First 5 rows of the dataset are :")
print(data)

#print the shape of the dataset
print("Shape of the dataset is : ", data.shape)

#print the statistical summary of the dataset
summary = df.describe()

information = df.info()
print("Statistics of the data is :", summary)
print("Information about the data is : ", information)

#visualize the data
sns.pairplot(df, hue="Species")
plt.show()

#scatter plot to show relationships between features.
plt.figure(figsize=(10, 6))
sns.scatterplot(x="SepalLengthCm", y="SepalWidthCm", hue="Species", data=df)
plt.title("Scatter Plot of Sepal Length vs Sepal Width")
plt.show()

#box plots to identify outliers
plt.figure(figsize=(10, 6))
sns.boxplot(x="Species", y="SepalLengthCm", data=df)
plt.title("Boxplot of Sepal Length by Species")
plt.show()

#histogram to visualize the distribution of the data
plt.figure(figsize=(10, 6))
sns.histplot(df["SepalLengthCm"], kde=True)
plt.title("Histogram of Sepal Length")
plt.show()

