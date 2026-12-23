
# Multi-Step Sales Outreach Agent

## Project Overview

A mock Sales Outreach Agent that reads prospect information from a CSV file, validates prospect records, searches mock company information, and enriches prospects with mock LinkedIn summaries.

## Features

- CSV prospect reader with validation.
- Email format validation.
- Required-field validation.
- Invalid row reporting.
- Mock company web search using JSON.
- Tool registry with READ risk level.
- Mock LinkedIn profile enrichment.
- Complete prospect enrichment workflow.

## Project Structure

```text
Sales-Outreach-Agent/
├── prospects.csv
├── csv_reader.py
├── company_data.json
├── mock_search.py
├── tool_registry.py
├── linkedin_data.json
├── linkedin_enrichment.py
├── main.py
├── README.md
└── .gitignore
```

## Requirements

- Python 3.13+
- No external Python packages required.

## Run the Project

```powershell
python csv_reader.py
python mock_search.py
python tool_registry.py
python linkedin_enrichment.py
python main.py
```

## Expected Results

- 10 valid prospects loaded.
- 1 invalid prospect skipped.
- Company news, products, and pain points retrieved from mock JSON data.
- LinkedIn summaries generated from mock JSON data.
- Company search and LinkedIn enrichment registered with READ risk level.

## Technologies

- Python
- CSV
- JSON
- Regular Expressions
- Git and GitHub

## Note

All company research and LinkedIn information in this project is mock data for learning purposes.
