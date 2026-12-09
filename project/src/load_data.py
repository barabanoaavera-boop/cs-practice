import csv

def load_data(filepath):
    data = []
    with open(filepath, mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            clean_row = {k.strip(): v for k, v in row.items()}
            data.append(clean_row)
    return data
