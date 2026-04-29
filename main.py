import os
from additional_module import load_leads, count_leads


def main():
    file_path = "leads.csv"
    if not os.path.exists(file_path):
        print("leads.csv not found. Place a CSV file in this folder.")
        return

    leads = load_leads(file_path)
    total = count_leads(leads)
    print(f"Total leads (raw): {total}")


if __name__ == "__main__":
    main()
