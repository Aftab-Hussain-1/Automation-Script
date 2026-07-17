# Task Automation Script (CodeAlpha - Task 3)

A menu-driven Python script that automates three common repetitive tasks in one program.

## Features

1. **Move JPG Files** — Moves all `.jpg`/`.jpeg` files from a source folder to a destination folder.
2. **Extract Emails** — Scans a `.txt` file and extracts all unique email addresses into a new file.
3. **Scrape Webpage Title** — Fetches a webpage and saves its `<title>` tag content along with the URL.

## Requirements

- Python 3.x
- `requests` library (only needed for option 3):
  ```bash
  pip install requests
  ```

## How to Run

```bash
python Automation.py
```

You'll see a menu:

```
1. Move all .jpg files from a folder to a new folder
2. Extract all email addresses from a .txt file
3. Scrape the title of a webpage and save it
4. Exit
```

Enter a number (1-4) and follow the prompts.

## Usage Examples

### Option 1: Move JPG Files
```
Enter the source folder path: C:\Photos
Enter the destination folder path: C:\Photos\JPGs
```
Creates the destination folder if it doesn't exist and moves all `.jpg`/`.jpeg` files into it.

### Option 2: Extract Emails
```
Enter the path of the .txt file to scan: contacts.txt
Enter the path/name of the output file (e.g., emails.txt): emails.txt
```
Uses a regex pattern to find all valid email formats and saves unique, sorted results.

### Option 3: Scrape Webpage Title
```
Enter the webpage URL (e.g., https://example.com): https://example.com
Enter the output file name (e.g., title.txt): title.txt
```
Fetches the page and extracts the `<title>` tag using regex (no external HTML parser needed).

## Key Concepts Used

- `os`, `shutil` — file/folder operations
- `re` — regex for email extraction and title scraping
- `requests` — HTTP requests for web scraping
- Basic file handling and menu-driven program structure

## Notes

- If `requests` isn't installed, Option 3 will show an error but the rest of the program still works.
- The email regex covers standard email formats; it isn't a full RFC-compliant validator.
