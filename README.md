# 🛒 Market Basket Analysis using Apriori Algorithm

## 📌 Project Overview
This project performs **Market Basket Analysis (MBA)** on an e-commerce dataset to uncover relationships between products frequently purchased together.

Using the Apriori algorithm, the project identifies **frequent itemsets** and generates **association rules** to support business decisions like cross-selling, bundling, and product placement.

---

## 🎯 Objectives
- Analyze transactional retail data
- Identify frequently purchased product combinations
- Generate association rules using support, confidence, and lift
- Provide actionable business insights

---

## 📊 Dataset
- **Name:** Online Retail Dataset (UK-based e-commerce)
- **Records:** 500,000+ transactions
- **Features:**
  - InvoiceNo
  - StockCode
  - Description
  - Quantity
  - InvoiceDate
  - CustomerID
  - Country

---

## ⚙️ Tech Stack
- Python
- Pandas
- mlxtend
- Matplotlib

---

## 🔄 Project Workflow

1. **Data Cleaning**
   - Removed null values
   - Filtered cancelled transactions
   - Removed negative quantities

2. **Data Transformation**
   - Converted transactional data into basket format (one-hot encoding)

3. **Frequent Itemsets**
   - Applied Apriori algorithm

4. **Association Rules**
   - Generated rules using confidence & lift

5. **Visualization**
   - Support vs Confidence scatter plot

---

## 📈 Key Metrics

- **Support:** Frequency of itemset
- **Confidence:** Likelihood of co-purchase
- **Lift:** Strength of association

---

## 📊 Results & Insights

- Identified strong product combinations for bundling
- Found high-lift rules indicating strong associations
- Enabled data-driven cross-selling strategies

---

## 📁 Project Structure

market-basket-analysis/
│
├── data/
│   └── Online Retail.xlsx
│
├── notebooks/
│   └── mba_analysis.ipynb
│
├── src/
│   ├── data_preprocessing.py
│   ├── apriori_model.py
│   └── utils.py
│
├── outputs/
│   ├── frequent_itemsets.csv
│   ├── association_rules.csv
│   └── plots.png
│
├── requirements.txt
├── README.md
└── main.py