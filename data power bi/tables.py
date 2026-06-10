import pandas as pd

# 1. Load Data
df = pd.read_csv("cleaned_ecommerce.csv")

# 2. Dim_Produit (Matching your column names)
# Using StockCode as the unique PK for products
dim_produit = df[['StockCode', 'Description', 'UnitPrice']].drop_duplicates(subset=['StockCode'])
# Ensuring these headers match your database structure
dim_produit.to_csv("Dim_Produit.csv", index=False)

# 3. Dim_Client (Matching your column names)
dim_client = df[['CustomerID', 'Country']].drop_duplicates(subset=['CustomerID'])
dim_client.to_csv("Dim_Client.csv", index=False)

# 4. Dim_Facture (Matching your column names)
dim_facture = df[['InvoiceNo', 'InvoiceDate', 'Country']].drop_duplicates(subset=['InvoiceNo'])
dim_facture.to_csv("Dim_Facture.csv", index=False)


print("Files generated with original column names: Dim_Produit, Dim_Client, Dim_Facture,")