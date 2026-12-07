from src.reporter import DataFrameReporter
import pandas as pd

def main():
    df = pd.read_csv('data/payments.csv')

    reporter_1 = DataFrameReporter()

    reporter_1.show_report(df)

if __name__ == '__main__': 
    main() 