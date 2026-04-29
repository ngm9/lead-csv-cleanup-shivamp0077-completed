import csv


def load_leads(file_path):
    leads = []
    with open(file_path, newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        for row in reader:
            leads.append(row)
    return leads


def count_leads(leads):
    return len(leads)
