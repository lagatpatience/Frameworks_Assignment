import pandas as pd

# Load metadata.csv (raw data) safely
df = pd.read_csv(
    r'C:\Users\HP\Desktop\python\Frameworks_Assignment\Frameworks\metadata.csv',
    low_memory=False
)

# Show preview
print("✅ Data loaded successfully. Here's the preview:")
print(df.head())

