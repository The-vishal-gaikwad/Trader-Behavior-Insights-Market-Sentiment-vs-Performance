
from src.insight import Pipeline

def main():
    pipe = Pipeline()

    # Step 1: Load datasets
    fear_greed_data, historical_data = pipe.injection()

    # Step 2: Clean & merge
    merged_data = pipe.cleaning(fear_greed_data, historical_data)

    # Step 3: Inspection (EDA logs)
    pipe.inspection(fear_greed_data, historical_data)

    print("\n\t\t MERGED DATA PREVIEW  ")
    print(merged_data.head())

    # Step 4: Visualization (saved to outputs/)
    pipe.visualization(merged_data)

    print("\n Analysis completed successfully")
    print(" Check the 'outputs/' folder for charts")

if __name__ == "__main__":
    main()
