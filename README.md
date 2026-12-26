# Customer segmentation (RFM analysis)

Groups retail customers by how recently, how often and how much they buy. The data is **synthetic**.

## Run it

    pip install -r requirements.txt
    python generate_data.py
    jupyter notebook notebooks/segmentation.ipynb

## Tableau dashboard

Connect to `outputs/customer_segments.csv` as a text file.

1. Bar chart: customers by segment.
2. Bar chart: share of revenue by segment.
3. Scatter: recency against monetary, coloured by segment, with customer_id on Detail.
4. Table: median recency, frequency and monetary by segment.
5. Put all four on one dashboard and let a segment click filter the others.

## Retention ideas (to be tested, not proven)

| Segment | Action |
| --- | --- |
| Best | Early access and loyalty rewards |
| Promising | Suggest related products |
| Needs attention | Reminder with a limited offer |
| Low engagement | Low-cost email, avoid heavy discounts |

## Results

![Segment profiles](outputs/segment_profiles.png)

![Customers and revenue by segment](outputs/revenue_share.png)

`outputs/winback_list.csv` lists high spenders with no order in over 180 days.
