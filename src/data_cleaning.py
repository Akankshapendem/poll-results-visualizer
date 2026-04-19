import pandas as pd

def clean_data(input_path, output_path):
    df = pd.read_csv(input_path)

    # Remove duplicates
    df = df.drop_duplicates()

    # Handle missing values
    df = df.dropna()

    # Standardize text
    df["Gender"] = df["Gender"].str.title()
    df["Preferred_Learning"] = df["Preferred_Learning"].str.title()

    # Convert categorical order
    df["Satisfaction"] = pd.Categorical(
        df["Satisfaction"],
        categories=["Low", "Medium", "High"],
        ordered=True
    )

    df.to_csv(output_path, index=False)
    return df