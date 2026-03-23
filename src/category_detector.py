def detect_category(column_name):
    column_name = column_name.lower()

    if "id" in column_name:
        return "Identifier"
    elif "email" in column_name:
        return "Contact Information"
    elif "date" in column_name:
        return "Date/Time"
    elif "salary" in column_name or "amount" in column_name:
        return "Financial"
    elif "age" in column_name:
        return "Demographic"
    else:
        return "General"