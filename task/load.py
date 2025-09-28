from prefect import task

@task
def load(df, output_path: str):
    df.to_csv(output_path, index=False)
    return f"Data saved to {output_path}"
