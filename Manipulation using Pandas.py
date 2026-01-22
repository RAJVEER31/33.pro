import pandas as pd
name=["raj","ram","ravi","rajesh"]
age=[23,45,34,22]
data={"Name":name,"Age":age}
df=pd.DataFrame(data)
print("Original DataFrame:")
print(df)

df['City'] = ['Delhi', 'Mumbai', 'Chennai', 'Kolkata']
print("\nDataFrame after adding 'City' column:")
print(df)   

df.drop('Age', axis=1, inplace=True)
print("\nDataFrame after removing 'Age' column:")
print(df)

df.rename(columns={'Name': 'Full Name'}, inplace=True)
print("\nDataFrame after renaming 'Name' column to 'Full Name':")
print(df)

filtered_df = df[df['City'] == 'Delhi']
print("\nFiltered DataFrame where City is 'Delhi':")
print(filtered_df)

sorted_df = df.sort_values(by='Full Name')
print("\nDataFrame sorted by 'Full Name':")
print(sorted_df)

sorted_df.reset_index(drop=True, inplace=True)
print("\nSorted DataFrame with reset index:")
print(sorted_df)

print("\nBasic statistics of the DataFrame:")
print(df.describe(include='all'))
print("\nDataFrame info:")
print(df.info())

print("\nFirst few rows of the DataFrame:")
print(df.head())
print("\nLast few rows of the DataFrame:")
print(df.tail())

df.to_csv('manipulated_data.csv', index=False)
print("\nDataFrame saved to 'manipulated_data.csv'")
