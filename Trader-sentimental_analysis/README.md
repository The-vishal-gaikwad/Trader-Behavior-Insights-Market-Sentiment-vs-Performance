# **Trader Behavior Insights: Market Sentiment vs Performance**

## **Project Overview**

This project examines the relationship between Bitcoin market sentiment and trader performance. By combining two datasets — the Bitcoin Fear & Greed Index and historical trading records from Hyperliquid — the analysis aims to understand how profitability and trading activity vary under different sentiment conditions.

## **Datasets**

### **1\. Bitcoin Market Sentiment**

* Columns: date, classification  
* Sentiment categories:  
  * Extreme Fear  
  * Fear  
  * Neutral  
  * Greed  
  * Extreme Greed

### **2\. Hyperliquid Trader Records**

* Key columns:  
  * Account  
  * Coin  
  * Execution Price  
  * Trade Size (USD / Tokens)  
  * Side (Buy/Sell)  
  * Timestamp  
  * Closed PnL  
  * Direction  
  * Fee

## **Workflow**

The analysis follows a structured process:

**Data Loading**  

1. Import both sentiment and trading datasets.  
2. **Data Cleaning and Preparation**  
   * Convert timestamps into readable dates.  
   * Align dates across datasets for merging.  
   * Fill missing sentiment values with Unknown.  
   * Use efficient data types to optimize memory usage.  
3. **Feature Creation**  
   * Flag profitable trades (is\_profitable).  
   * Calculate absolute profit/loss (abs\_pnl).  
   * Shorten account IDs for readability.

**Data Merging**  

4. Combine trader records with sentiment data by date.  
5. **Analysis and Visualization**  
   * Compare average PnL across sentiment categories.  
   * Count trades under each sentiment condition.

## **Key Findings**

### **Profitability by Sentiment**

* **Extreme Greed** delivers the highest average profits.  
* **Fear** also shows strong profit potential, suggesting contrarian strategies.  
* Neutral and Extreme Fear phases tend to be less profitable.

### **Trading Activity**

* Most trades occur during Fear and Greed phases.  
* Extreme sentiment periods are less common but reveal distinct performance patterns.

## **Visual Outputs**

The following charts are  saved in the outputs/ folder:

avg\_pnl\_by\_sentiment.png

![][image1]

Explanation:

**Plot 1: Average PnL by Market Sentiment**

1. Extreme Greed- Highest **average** PnL

   1. Traders perform best when the market is aggressively bullish.

2. Fear- Surprisingly strong average PnL

   1. Indicates contrarian or disciplined traders profit during fear.

3. Greed- Moderate profitability

   1. Overconfidence may reduce returns.

4. Neutral- Low PnL

   1. Sideways markets \= fewer opportunities.

5. Extreme Fear- Near-zero PnL

   1. Panic conditions are hardest to trade profitably.

   

2\. Trade\_count\_by\_sentiment.png

![][image2]

1. Unknown sentiment dominates trade count

2. Due to missing sentiment dates (expected in real-world data).

3. Fear & Greed have high activity

4. Traders are most active during emotional markets.

5. Extreme sentiments have fewer trades

6. Extreme conditions occur less frequently.

(for both output images checout /output folder)

## **How to Run**

Execute the following command:

**Bash: python [main.py](http://main.py)**

## **Conclusion**

Market sentiment significantly influences both trader behavior and profitability.  
 Understanding these patterns can help design sentiment-aware trading strategies  
 that improves decision-making in crypto markets.


## Author- Vishal Gaikwad
           gaikwadvishal2226@outlook.com

