# Atlas Course Scraper

This project contains an asynchronous Python web scraper (Tester) that extracts structured course data from the University of Michigan Atlas system using Playwright.

## Features
- Automates Atlas search and retrieves course URLs
- Extracts credits, description, offered terms, prerequisites
- Saves results into a CSV file with incremental saving
- Uses Playwright with stored authentication (`auth_atlas.json`)
- Runs asynchronously with `asyncio`

## Project Files
- `notebook.ipynb`
- `environment.yml`
- `GDSC_course_clean.csv` (input)
- `courses_info_full.csv` (output)
- `auth_atlas.json`
- `README.md`

## Setup

### 1. Create Conda Environment
```
conda env create -f environment.yml
conda activate atlas-scraper
```

### 2. Install Playwright Browser
```
playwright install chromium
```

### 3. Set Up Authentication
```
playwright codegen https://atlas.ai.umich.edu --save-storage=auth_atlas.json
```
Log in, then close the window.

## Input CSV
The input file must contain:
- `Course_ID`
- `Course_Title`

Example: `GDSC_course_clean.csv`

## Running the Scraper
Inside the notebook:
```python
results_df = await comprehensive_scrape_atlas(
    "./GDSC_course_clean.csv",
    "courses_info_full.csv"
)
```

## Output
A CSV file named `courses_info_full.csv` containing:
- Course ID
- Title
- Canonical URL
- Credits
- Description
- Offered terms
- Prerequisites
- Error messages (if any)

## Notes
- Ensure `auth_atlas.json` is valid before scraping.
- Browser runs in non-headless mode for reliability.
