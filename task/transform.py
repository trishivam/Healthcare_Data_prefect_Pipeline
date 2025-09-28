from prefect import task
import pandas as pd


@task
def transform(df):
    # Example transformations
    df['Bill_Category'] = df['Bill_Amount'].apply(
        lambda x: 'Low' if x < 1000 else ('Medium' if x < 3000 else 'High')
    )
    df['Visit_Date'] = pd.to_datetime(df['Visit_Date'])
    return df
