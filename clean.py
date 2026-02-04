import pandas as pd
import sys

def main():
    input1 = sys.argv[1]
    input2 = sys.argv[2]
    output = sys.argv[3]
    df_contact = pd.read_csv(input1)
    df_other = pd.read_csv(input2)
    df_merged = pd.merge(df_contact, df_other, left_on='respondent_id', right_on='id', how='inner').drop(columns=['id'])

    df_cleaned = df_merged.dropna()

    df_cleaned = df_cleaned[~df_cleaned['job'].str.contains('insurance', case=False, na=False)]

    df_cleaned.to_csv(output, index=False)
    print(f"Cleaned data shape: {df_cleaned.shape}")
if __name__ == "__main__":
    main()