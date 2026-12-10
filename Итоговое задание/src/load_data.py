import csv

def load_sales_data(filepath):
    records = []
    
    with open(filepath, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            records.append({
                "order_id": row["order_id"],
                "date": row["date"],
                "month": row["date"][:7],  
                "city": row["city"],
                "category": row["category"],
                "price": float(row["price"]),
                "quantity": int(row["quantity"]),
                "payment_method": row["payment_method"],
            })
    return records
