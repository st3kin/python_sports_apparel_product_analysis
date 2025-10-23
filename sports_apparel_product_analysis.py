# Importing libraries
import pandas as pd

# Loading the data
brands = pd.read_csv('CSV_files/brands.csv') 
finance = pd.read_csv('CSV_files/finance.csv')
info = pd.read_csv('CSV_files/info.csv')
reviews = pd.read_csv('CSV_files/reviews.csv')

merged = (
    brands
    .merge(finance, on='product_id', how='inner')
    .merge(info, on='product_id', how='inner')
    .merge(reviews, on='product_id', how='inner')
)

merged = merged.dropna()

merged.head()

# What is the volume of products and average revenue for Adidas and Nike products based on listing price quartiles?

adidas_nike = merged[merged['brand'].isin(['Adidas', 'Nike'])]

adidas_nike['price_label'] = pd.qcut(
    adidas_nike['listing_price'],
    q=4,
    labels=['Budget', 'Average', 'Expensive', 'Elite']
)

adidas_vs_nike = (
    adidas_nike.groupby(['brand', 'price_label'], as_index=False)
    .agg(
        num_products=('price_label', 'count'),
        mean_revenue=('revenue', 'mean')
    ).round(2)
)

print(adidas_vs_nike.head(8))

# Do any differences exist between the word count of a product's description and its mean rating?

merged['description_length'] = merged['description'].str.len()
bins = [0, 100, 200, 300, 400, 500, 600, 700]
labels = ['100', '200', '300', '400', '500', '600', '700']

merged['description_length'] = pd.cut(merged['description_length'], labels=labels, bins=bins)

description_lengths = merged.groupby('description_length', as_index=False).agg(
    mean_rating=('rating', 'mean'),
    num_reviews=('reviews', 'sum')
    ).round(2)


print(description_lengths)
