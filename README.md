# Task Overview
Utkrusht is a proof-of-skills marketplace that collects leads from various sources like web signup forms, email campaigns, and partner referrals. These leads are exported into a CSV file called `leads.csv`, but the raw data often includes missing emails, inconsistent casing, and duplicate entries. You are updating a small Python script so that Utkrusht can reliably clean this lead data for basic reporting and further processing.

### Objectives
- Load lead data from a `leads.csv` file using Python and process it in memory.
- Normalize email addresses by trimming whitespace and converting them to lowercase.
- Remove any rows that do not contain a usable email address after normalization.
- Remove duplicate leads based on the normalized email address, keeping only the first occurrence.
- Write the cleaned leads to a new CSV file named `cleaned_leads.csv` with the same columns: `name`, `email`, and `source`.
- Generate a `report.txt` file that summarizes the total input rows, the number of cleaned rows, and the number of unique sources in the cleaned data.

### How to Verify
- Review the existing `leads.csv` file or create a small sample file with a header row `name,email,source` and several data rows.
- Run the script and confirm it produces a console message and creates (or updates) both `cleaned_leads.csv` and `report.txt` in the same folder.
- Open `cleaned_leads.csv` and check that:.
- Only rows with non-empty, usable email addresses are present.
- Each email is in lowercase and has no leading or trailing spaces.

### Helpful Tips
- Consider how you will keep track of which email addresses you have already seen when deciding whether to write a row to the cleaned CSV.
- Think about how to safely handle rows where the `email` value might be missing, empty, or contain only spaces before deciding to keep or drop them.
- Explore Python's built-in tools for working with strings so you can normalize email values without changing the overall data structure too much.
- Review how the current script reads rows from the CSV file and think about where in that flow it makes the most sense to apply your cleaning and filtering logic.
- Consider using simple data structures like lists, dictionaries, and sets to store temporary state.
