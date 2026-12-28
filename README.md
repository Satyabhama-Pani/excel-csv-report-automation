# Excel/CSV Report Automation

A Python program that reads a messy orders CSV file, cleans the data,
and generates a simple summary report.

## What it does

- Reads orders from a CSV file using Python's built-in `csv` module
- Removes extra spaces from names, categories and amounts
- Skips cancelled orders
- Skips rows with a missing or invalid amount without stopping
- Calculates total completed orders and total amount
- Calculates category-wise totals and finds the top category
- Writes the summary to a new file, `summary_report.csv`

## Sample result

Using the included sample data (10 orders, including cancelled and
invalid rows), the program produces:

- Total completed orders: 7
- Total amount: 38650
- Top category: Electronics (22000)
- Electronics total: 22000
- Furniture total: 13000
- Grocery total: 3650

## Files

- `report_automation.py` — the main program
- `sample_orders.csv` — sample input data for practice
- `summary_report.csv` — the generated report

## How to run

    python report_automation.py

The input file should have these columns:
`order_id, customer, category, amount, status`

## Author

[Satyabhama Pani](https://github.com/Satyabhama-Pani)
## Note

The sample data is practice data created for this project.
No client data is used.