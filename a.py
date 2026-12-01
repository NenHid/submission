#.\venv\Scripts\activate
import pandas as pd

# Load the dataset
the_file = "sports_data_missing.csv"
df = pd.read_csv(the_file)
print(df)

# Display the first few rows
print(df.head())

# Display info about DataFrame
df.info()