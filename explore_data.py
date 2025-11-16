import pandas as pd

# Load the PCOS dataset
df = pd.read_excel('Newapp/assets/dataset/PCOS_data_without_infertility.xlsx', sheet_name='Full_new')

print("Dataset shape:", df.shape)
print("\nColumns:", df.columns.tolist())
print("\nData types:")
print(df.dtypes)
print("\nFirst few rows:")
print(df.head())
print("\nMissing values:")
print(df.isnull().sum())
print("\nUnique values in target column 'Cycle length(days)':")
print(df['Cycle length(days)'].unique())
print("\nValue counts for target:")
print(df['Cycle length(days)'].value_counts())
