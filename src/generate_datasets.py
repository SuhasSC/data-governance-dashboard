import csv
import random
import os
from faker import Faker

fake = Faker()

data_folder = "data"

datasets = [
    ("employees.csv", ["emp_id", "name", "email", "department", "salary", "experience"]),
    ("customers.csv", ["customer_id", "name", "email", "city", "country", "signup_date"]),
    ("products.csv", ["product_id", "product_name", "category", "price", "stock", "supplier"]),
    ("sales.csv", ["sale_id", "product_id", "customer_id", "quantity", "sale_date", "region"]),
    ("finance.csv", ["transaction_id", "account_name", "amount", "transaction_type", "date", "status"]),
    ("hr_records.csv", ["record_id", "employee_name", "position", "joining_date", "location", "grade"]),
    ("inventory.csv", ["item_id", "item_name", "warehouse", "quantity", "reorder_level", "last_updated"]),
    ("projects.csv", ["project_id", "project_name", "manager", "start_date", "end_date", "budget"]),
    ("support.csv", ["ticket_id", "customer_name", "issue_type", "priority", "status", "created_date"]),
    ("marketing.csv", ["campaign_id", "campaign_name", "channel", "budget", "start_date", "end_date"]),
]

os.makedirs(data_folder, exist_ok=True)

for filename, headers in datasets:
    file_path = os.path.join(data_folder, filename)

    with open(file_path, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(headers)

        for i in range(1, 11):
            row = []
            for column in headers:
                if "id" in column:
                    row.append(i)
                elif "name" in column:
                    row.append(fake.name())
                elif "email" in column:
                    row.append(fake.email())
                elif "department" in column:
                    row.append(random.choice(["HR", "IT", "Finance", "Sales"]))
                elif "salary" in column:
                    row.append(random.randint(30000, 120000))
                elif "experience" in column:
                    row.append(random.randint(1, 15))
                elif "city" in column:
                    row.append(fake.city())
                elif "country" in column:
                    row.append(fake.country())
                elif "date" in column:
                    row.append(fake.date_between(start_date='-3y', end_date='today'))
                elif "price" in column or "amount" in column or "budget" in column:
                    row.append(random.randint(1000, 50000))
                elif "stock" in column or "quantity" in column:
                    row.append(random.randint(1, 500))
                elif "region" in column:
                    row.append(random.choice(["North", "South", "East", "West"]))
                elif "status" in column:
                    row.append(random.choice(["Open", "Closed", "Pending", "Completed"]))
                elif "priority" in column:
                    row.append(random.choice(["Low", "Medium", "High"]))
                elif "supplier" in column:
                    row.append(fake.company())
                elif "channel" in column:
                    row.append(random.choice(["Email", "Social Media", "TV", "Radio"]))
                else:
                    row.append(fake.word())

            writer.writerow(row)

print("✅ 10 CSV files generated successfully!")