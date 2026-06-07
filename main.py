# # 🧠 main.py (Entry Script)

# import pandas as pd
# from src.data_preprocessing import clean_data, create_basket
# from src.apriori_model import run_apriori, generate_rules

# # Load dataset
# df = pd.read_excel('data/Online Retail.xlsx')

# # Preprocess data
# df_clean = clean_data(df)

# # Create basket
# basket = create_basket(df_clean)

# # Run Apriori
# frequent_items = run_apriori(basket)

# # Generate rules
# rules = generate_rules(frequent_items)

# # Save outputs
# frequent_items.to_csv('outputs/frequent_itemsets.csv', index=False)
# rules.to_csv('outputs/association_rules.csv', index=False)

# print("✅ Analysis completed. Results saved in outputs/")



# import pandas as pd
# import os
# from src.data_preprocessing import clean_data, create_basket
# from src.apriori_model import run_apriori, generate_rules

# # Ensure output directory exists
# os.makedirs('outputs', exist_ok=True)

# def main():
#     print("📥 Loading dataset...")
#     df = pd.read_excel('data/Online Retail.xlsx')

#     print("🧹 Cleaning data...")
#     df_clean = clean_data(df)

#     print("🧺 Creating basket...")
#     basket = create_basket(df_clean)

#     print("🔍 Running Apriori...")
#     frequent_items = run_apriori(basket)

#     print("📊 Generating rules...")
#     rules = generate_rules(frequent_items)

#     print("💾 Saving results...")
#     frequent_items.to_csv('outputs/frequent_itemsets.csv', index=False)
#     rules.to_csv('outputs/association_rules.csv', index=False)

#     print("✅ Analysis completed successfully!")

# if __name__ == "__main__":
#     main()


import pandas as pd
import os
import re
from src.data_preprocessing import clean_data, create_basket
from src.apriori_model import run_apriori, generate_rules

# Ensure output directory exists
os.makedirs('outputs', exist_ok=True)

def clean_rules_for_powerbi(input_path, output_path):
    df = pd.read_csv(input_path)

    def clean_frozenset(val):
        items = re.findall(r"'([^']+)'", str(val))
        return ' + '.join(items)

    df['antecedents'] = df['antecedents'].apply(clean_frozenset)
    df['consequents'] = df['consequents'].apply(clean_frozenset)

    for col in ['support', 'confidence', 'lift', 'leverage', 'conviction']:
        if col in df.columns:
            df[col] = df[col].round(4)

    df.to_csv(output_path, index=False)
    print("✅ Clean CSV saved for Power BI!")

def main():
    print("📥 Loading dataset...")
    df = pd.read_excel('data/Online Retail.xlsx')

    print("🧹 Cleaning data...")
    df_clean = clean_data(df)

    print("🧺 Creating basket...")
    basket = create_basket(df_clean)

    print("🔍 Running Apriori...")
    frequent_items = run_apriori(basket)

    print("📊 Generating rules...")
    rules = generate_rules(frequent_items)

    print("💾 Saving results...")
    frequent_items.to_csv('outputs/frequent_itemsets.csv', index=False)
    rules.to_csv('outputs/association_rules.csv', index=False)

    print("🧼 Cleaning rules for Power BI...")
    clean_rules_for_powerbi(
        'outputs/association_rules.csv',
        'outputs/association_rules_clean.csv'
    )

    print("✅ Analysis completed successfully!")

if __name__ == "__main__":
    main()