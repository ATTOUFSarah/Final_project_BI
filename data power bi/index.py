import pandas as pd
import matplotlib.pyplot as plt

#1.load data
df=pd.read_csv("data.csv", encoding='ISO-8859-1')
print(df.head())
print(df.info())
#2. check null+ dupcliated values
print(df.isnull().sum())
print(f" number of duplicates is: { df.duplicated().sum()}")
#3.clean data
df=df.drop_duplicates()
df=df.dropna(subset=['CustomerID']) #remove null values for column customerid
df['InvoiceDate']=pd.to_datetime(df['InvoiceDate'])#change type of data from object/text to number
df['TotalPrice']=df['Quantity']*df['UnitPrice']
print(df.head())

print(df.describe())#returns statistic measures
print(f"number of unique customers: {df['CustomerID'].nunique()}")
print(df['Description'].value_counts().head(5))#top 5 products, we used description because it has the name of the producti + valuecounts-> counts each head how many time it was repeated on the table

top_products_revenue = (
    df.groupby('Description')['TotalPrice']
      .sum()
      .sort_values(ascending=False)
      .head(5)
)

print(top_products_revenue)
df['MonthYear']=df['InvoiceDate'].dt.to_period('M')
monthly_revenue=(df.groupby('MonthYear')['TotalPrice']
      .sum()
      .reset_index()
)
print(monthly_revenue.head())

plt.figure(figsize=(10,5))
plt.plot(monthly_revenue['MonthYear'].astype(str), monthly_revenue['TotalPrice'], marker='o')
plt.xticks(rotation=45)
plt.title("Monthly Revenue Trend")
plt.xlabel("Month-Year")
plt.ylabel("Revenue")
plt.show()


top_countries = (
    df[df['Country'] != 'United Kingdom']
    .groupby('Country')['TotalPrice']
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

print(top_countries)

df.to_csv("cleaned_ecommerce.csv", index=False)



