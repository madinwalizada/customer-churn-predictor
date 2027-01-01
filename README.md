# Customer Churn Predictor

A machine learning app that estimates how likely a telecom customer is to leave, so the company can act before losing them.

**[Try the live app](PASTE_YOUR_LINK_HERE)**

## Results

Tested on 1,409 customers the model had never seen:

|                                               | Default 50% cutoff | Chosen 30% cutoff |
| --------------------------------------------- | ------------------ | ----------------- |
| Leavers caught (recall)                       | 48%                | **78%**           |
| Flagged customers who really left (precision) | 59%                | 52%               |
| Accuracy                                      | 77.5%              | 74.8%             |

I chose the 30% cutoff because missing a customer who leaves usually costs more than a false alarm.

## Key findings

- **Contract:** 42.7% of month-to-month customers left, compared with 2.8% on two-year contracts.
- **Internet service:** 41.9% of fiber optic customers left, compared with 19.0% on DSL.
- **Tenure:** customers who left had stayed 18 months on average, compared with 38 for those who stayed.

These patterns show links, not proven causes.

## How it works

1. Explored and cleaned data on 7,043 customers from the Telco Customer Churn dataset.
2. Trained a logistic regression model in a scikit-learn pipeline using contract, internet service, tenure and monthly bill.
3. Built an interactive app with Streamlit.

**Tools:** Python, pandas, scikit-learn, Streamlit

## Run the app locally

```
pip install -r requirements.txt
streamlit run app.py
```
