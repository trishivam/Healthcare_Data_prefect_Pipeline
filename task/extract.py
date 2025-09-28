from prefect import task
import pandas as pd

@task
def extract(path: str):
    df = pd.read_excel(path)
    return df
