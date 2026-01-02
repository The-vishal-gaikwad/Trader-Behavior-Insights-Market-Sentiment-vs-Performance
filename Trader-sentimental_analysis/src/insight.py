

import pandas as pd
import os
import matplotlib
matplotlib.use("Agg")  
import matplotlib.pyplot as plt


class Pipeline:

    def injection(self):
        fear_greed_data = pd.read_csv("data/fear_greed_index.csv")
        historical_data = pd.read_csv("data/historical_data.csv")
        return fear_greed_data, historical_data


    def inspection(self, fear_greed_data, historical_data):

        print("\n\t\tFear & Greed Data\n")
        print(fear_greed_data.head())
        print(fear_greed_data.info())
        print(fear_greed_data.isnull().sum())

        print("\n\t\tHistorical Trading Data\n")
        print(historical_data.head())
        print(historical_data.info())
        print(historical_data.isnull().sum())


    def cleaning(self, fear_greed_data, historical_data):

        # -------- Fear & Greed Data --------
        fear_greed_data["date"] = pd.to_datetime(
            fear_greed_data["date"], errors="coerce"
        )
        fear_greed_data["Date"] = fear_greed_data["date"].dt.normalize()

        fear_greed_data["classification"] = (
            fear_greed_data["classification"].astype("category")
        )

        fear_greed_data = (
            fear_greed_data[["Date", "classification"]]
            .copy()   # IMPORTANT
        )
        fear_greed_data.dropna(subset=["Date"], inplace=True)

        # -------- Historical Data --------
        historical_data["Timestamp IST"] = pd.to_datetime(
            historical_data["Timestamp IST"], errors="coerce"
        )
        historical_data["Date"] = historical_data["Timestamp IST"].dt.normalize()

        for col in ["Side", "Direction", "Coin"]:
            historical_data[col] = historical_data[col].astype("category")

        historical_data["account_short"] = (
            historical_data["Account"].str[:6]
            + "..."
            + historical_data["Account"].str[-4:]
        )

        historical_data["account_id"] = (
            historical_data["Account"].astype("category").cat.codes
        )

        historical_data.dropna(subset=["Date"], inplace=True)

        # -------- Merge --------
        merged_data = pd.merge(
            historical_data,
            fear_greed_data,
            on="Date",
            how="left"
        )

        merged_data.rename(
            columns={"classification": "sentiment"},
            inplace=True
        )

        merged_data["sentiment"] = (
            merged_data["sentiment"]
            .astype("category")
            .cat.add_categories(["Unknown"])
            .fillna("Unknown")
        )

        # -------- Metrics --------
        merged_data["is_profitable"] = merged_data["Closed PnL"] > 0
        merged_data["abs_pnl"] = merged_data["Closed PnL"].abs()

        print("\nSentiment Distribution:")
        print(merged_data["sentiment"].value_counts())

        return merged_data


    def visualization(self, merged_data):

        os.makedirs("outputs", exist_ok=True)

        # -------- Plot 1: Avg PnL --------
        avg_pnl = (
            merged_data
            .groupby("sentiment", observed=True)["Closed PnL"]
            .mean()
            .sort_values(ascending=False)
        )

        plt.figure(figsize=(8, 5))
        avg_pnl.plot(kind="bar")
        plt.title("Average PnL by Market Sentiment")
        plt.xlabel("Market Sentiment")
        plt.ylabel("Average PnL")
        plt.tight_layout()
        plt.savefig("outputs/avg_pnl_by_sentiment.png")
        plt.close()

        # -------- Plot 2: Trade Count --------
        trade_count = merged_data["sentiment"].value_counts()

        plt.figure(figsize=(8, 5))
        trade_count.plot(kind="bar")
        plt.title("Trade Count by Market Sentiment")
        plt.xlabel("Market Sentiment")
        plt.ylabel("Number of Trades")
        plt.tight_layout()
        plt.savefig("outputs/trade_count_by_sentiment.png")
        plt.close()

        print("Visualizations saved in outputs/")
