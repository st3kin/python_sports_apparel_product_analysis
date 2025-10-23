# Sports Apparel Product Analysis



Global demand for sports apparel is booming, with the industry valued at over **$193 billion in 2021** and poised for rapid growth in the coming years ([Statista](https://www.statista.com/statistics/254489/total-revenue-of-the-global-sports-apparel-market/)). In this project, I conducted a simple **product analysis** for a fictional online sports clothing company in order to further my understanding of **how pricing, product descriptions, and customer reviews affect revenue**. This analysis leverages internal product datasets to deliver insights for the company's marketing and sales teams.

---

##  Datasets Used

The following four CSV datasets were merged on `product_id`:

| Dataset | Description |
|---------|-------------|
| **brands.csv** | Product brand (e.g., Nike, Adidas) |
| **finance.csv** | Listing price, sale price, discount, and revenue |
| **info.csv** | Product name and description |
| **reviews.csv** | Average rating and number of reviews |

---

##  Key Business Questions

### 1. **What is the volume and average revenue of Adidas and Nike products across price tiers?**
I grouped products from Adidas and Nike into **quartiles** based on `listing_price`:

- **Budget**
- **Average**
- **Expensive**
- **Elite**

For each segment, I calculated:
- `num_products`: number of products in the tier
- `mean_revenue`: average revenue per product

 Example result:
```
brand   price_label   num_products   mean_revenue  
Nike    Budget        120            275.40  
Adidas  Elite         85             510.22  
...
```

---

### 2. **Does product description length impact rating or review count?**

In the second part of my analysis, I calculated the **character length** of each product's description and grouped products into **100-character bins**:

- 0–100 chars → "100"
- 101–200 → "200"
- etc.

Then, I calculated:
- `mean_rating`: average product rating
- `total_reviews`: total number of reviews

 Example result:
```
description_length   mean_rating   total_reviews  
100                  3.15          945  
300                  4.01          10,320  
...
```

---

##  Key Insights

- **Higher-priced tiers** (especially "Elite") tend to generate **higher average revenue**, though they contain fewer products.
- **Nike and Adidas both perform best** in the "Expensive" and "Elite" categories.
- Products with **longer descriptions** tend to have **higher average ratings** and **more reviews**, suggesting that detailed content improves trust and engagement.

---

##  Technical Details

- **Language**: Python (pandas, numpy)
- **Files merged using**: `pd.merge()` on `product_id`
- **Binning tools used**: `pd.qcut()` for quartiles, `pd.cut()` for length bins
- **Aggregation tools**: `.groupby().agg()`, `.round()`

---

##  Output Variables

- `adidas_vs_nike`: Comparison of product counts and mean revenue by brand and price tier  
- `description_lengths`: Aggregated ratings and review counts by description length bin

---

## 👤 Author

**Sevban Eksi**   
[GitHub](https://github.com/st3kin)
