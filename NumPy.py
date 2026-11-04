import numpy as np
import pandas as pd

df = pd.read_excel('data_Maroc.xlsx', header=1)

# print(df.info())

print(df.head())

print(df.dtypes)

print(df.shape)

print(df['Villes'].unique())
print(df['Villes'].nunique())