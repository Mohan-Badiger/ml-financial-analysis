import pandas as pd
from config.config import EXCEL_PATH
from scripts.fetch_data import fetch_company_data
from scripts.analyze_data import analyze_financials
from scripts.store_data import store_analysis

def main():
    df = pd.read_excel(EXCEL_PATH)
    company_ids = df["company_id"].astype(str).tolist()

    for company_id in company_ids:
        try:
            print("-" * 50)
            print(f"Analyzing {company_id}")

            data = fetch_company_data(company_id)
            analysis = analyze_financials(company_id, data)
            store_analysis(analysis)

            print("PROS:")
            for i, pro in enumerate(analysis["pros"][:3], start=1):
                print(f"  {i}. {pro}")

            print("CONS:")
            for i, con in enumerate(analysis["cons"][:3], start=1):
                print(f"  {i}. {con}")

        except Exception as e:
            print(f"❌ Error for {company_id}: {e}")

if __name__ == "__main__":
    main()
