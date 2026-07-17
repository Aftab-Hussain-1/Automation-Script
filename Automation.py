"""
CodeAlpha Python Internship - Task 3: Task Automation with Python Scripts
--------------------------------------------------------------------------
Goal: Automate a small, real-life repetitive task.

This script implements ALL THREE suggested ideas from the task sheet, in one
menu-driven program, so you can choose whichever one fits your submission:

  1. Move all .jpg files from a folder to a new folder.
  2. Extract all email addresses from a .txt file and save them to another file.
  3. Scrape the title of a fixed webpage and save it.

Key concepts used: os, shutil, re, requests, file handling.

How to run:
    python CodeAlpha_TaskAutomation.py

Then follow the on-screen menu.
"""

import os
import re
import shutil

try:
    import requests
except ImportError:
    requests = None  # Only needed for option 3 (web scraping)


# ---------------------------------------------------------------------------
# Option 1: Move all .jpg files from a source folder to a destination folder
# ---------------------------------------------------------------------------
def move_jpg_files():
    source = input("Enter the source folder path: ").strip()
    destination = input("Enter the destination folder path: ").strip()

    if not os.path.isdir(source):
        print(f"Error: source folder '{source}' does not exist.")
        return

    # Create destination folder if it doesn't exist
    os.makedirs(destination, exist_ok=True)

    moved_count = 0
    for filename in os.listdir(source):
        if filename.lower().endswith(".jpg") or filename.lower().endswith(".jpeg"):
            src_path = os.path.join(source, filename)
            dst_path = os.path.join(destination, filename)

            if os.path.isfile(src_path):
                shutil.move(src_path, dst_path)
                moved_count += 1
                print(f"Moved: {filename}")

    print(f"\nDone! {moved_count} .jpg file(s) moved to '{destination}'.")


# ---------------------------------------------------------------------------
# Option 2: Extract all email addresses from a .txt file
# ---------------------------------------------------------------------------
def extract_emails():
    input_file = input("Enter the path of the .txt file to scan: ").strip()
    output_file = input("Enter the path/name of the output file (e.g., emails.txt): ").strip()

    if not os.path.isfile(input_file):
        print(f"Error: file '{input_file}' does not exist.")
        return

    email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

    with open(input_file, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    found_emails = re.findall(email_pattern, content)
    unique_emails = sorted(set(found_emails))

    with open(output_file, "w", encoding="utf-8") as f:
        for email in unique_emails:
            f.write(email + "\n")

    print(f"\nDone! Found {len(unique_emails)} unique email address(es).")
    print(f"Saved to '{output_file}'.")


# ---------------------------------------------------------------------------
# Option 3: Scrape the title of a fixed webpage and save it
# ---------------------------------------------------------------------------
def scrape_title():
    if requests is None:
        print("Error: the 'requests' library is not installed.")
        print("Install it with: pip install requests")
        return

    url = input("Enter the webpage URL (e.g., https://example.com): ").strip()
    output_file = input("Enter the output file name (e.g., title.txt): ").strip()

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Error fetching the page: {e}")
        return

    # Simple regex-based title extraction (avoids needing BeautifulSoup)
    match = re.search(r"<title[^>]*>(.*?)</title>", response.text, re.IGNORECASE | re.DOTALL)

    if match:
        title = match.group(1).strip()
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(f"URL: {url}\n")
            f.write(f"Title: {title}\n")

        print(f"\nDone! Page title: '{title}'")
        print(f"Saved to '{output_file}'.")
    else:
        print("Could not find a <title> tag on that page.")


# ---------------------------------------------------------------------------
# Main menu
# ---------------------------------------------------------------------------
def main():
    print("=" * 60)
    print(" CodeAlpha - Task 3: Task Automation with Python Scripts")
    print("=" * 60)
    print("Choose an automation task to run:\n")
    print("  1. Move all .jpg files from a folder to a new folder")
    print("  2. Extract all email addresses from a .txt file")
    print("  3. Scrape the title of a webpage and save it")
    print("  4. Exit")

    choice = input("\nEnter your choice (1-4): ").strip()

    if choice == "1":
        move_jpg_files()
    elif choice == "2":
        extract_emails()
    elif choice == "3":
        scrape_title()
    elif choice == "4":
        print("Goodbye!")
    else:
        print("Invalid choice. Please run the script again and enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
