#!/usr/bin/env python3
"""Quick headless exploration of theclubmash.com"""

from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    
    print("Navigating to theclubmash.com...")
    page.goto("https://theclubmash.com/")
    time.sleep(5)
    
    print(f"\nTitle: {page.title()}")
    print(f"URL: {page.url}")
    
    # Get all visible text
    body_text = page.locator("body").text_content()
    print(f"\n=== BODY TEXT ===\n{body_text[:2000] if body_text else 'None'}")
    
    # Get HTML
    html = page.content()
    print(f"\n=== HTML (first 3000 chars) ===\n{html[:3000]}")
    
    # Find buttons
    buttons = page.locator("button").all()
    print(f"\n=== BUTTONS ({len(buttons)} found) ===")
    for i, btn in enumerate(buttons[:10]):
        try:
            print(f"  {i}: '{btn.text_content()[:80] if btn.text_content() else 'empty'}'")
        except Exception as e:
            print(f"  {i}: error - {e}")
    
    browser.close()
    print("\nDone!")
