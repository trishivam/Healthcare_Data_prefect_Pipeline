
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from prefect import flow
from task.extract import extract
from task.transform import transform
from task.load import load

@flow(name="Healthcare ETL Pipeline")
def etl_pipeline(excel_path: str, output_csv: str):
    raw_data = extract(excel_path)
    transformed_data = transform(raw_data)
    result = load(transformed_data, output_csv)
    print(result)

if __name__ == "__main__":
    etl_pipeline(r"C:\Users\Shivam Tripathi\Desktop\Projects\Healthcare_Data_prefect_Pipeline\data\healthcare_dataset_Sample.xlsx",
                  r"C:\Users\Shivam Tripathi\Desktop\Projects\Healthcare_Data_prefect_Pipeline\data\processed_healthcare_data.csv")
