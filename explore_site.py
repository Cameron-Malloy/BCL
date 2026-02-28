#!/usr/bin/env python3
"""
Quick script to explore theclubmash.com structure
"""

from playwright.sync_api import sync_playwright
import time

def explore():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        print("Navigating to theclubmash.com...")
        page.goto("https://theclubmash.com/")
        
        # Wait for page to load
        time.sleep(3)
        
        print("\n=== PAGE TITLE ===")
        print(page.title())
        
        print("\n=== PAGE URL ===")
        print(page.url)
        
        print("\n=== ALL BUTTONS ===")
        buttons = page.locator("button").all()
        for i, btn in enumerate(buttons):
            try:
                text = btn.text_content()
                print(f"  Button {i}: '{text}' - visible: {btn.is_visible()}")
            except:
                pass
        
        print("\n=== ALL CLICKABLE DIVS ===")
        divs = page.locator("div[role='button'], div[onclick], div.clickable, div[class*='card'], div[class*='club'], div[class*='option']").all()
        for i, div in enumerate(divs[:20]):  # Limit to first 20
            try:
                text = div.text_content()
                if text and len(text.strip()) < 100:
                    print(f"  Div {i}: '{text.strip()}' - visible: {div.is_visible()}")
            except:
                pass
        
        print("\n=== LOOKING FOR BERKELEY CONSULTING ===")
        bcl = page.locator("text=Berkeley Consulting").all()
        print(f"  Found {len(bcl)} elements containing 'Berkeley Consulting'")
        for i, el in enumerate(bcl):
            try:
                print(f"    Element {i}: visible={el.is_visible()}")
            except:
                pass
        
        print("\n=== ALL TEXT CONTENT (sample) ===")
        body_text = page.locator("body").text_content()
        print(body_text[:1000] if body_text else "No text content")
        
        print("\n=== HTML STRUCTURE (first 2000 chars) ===")
        html = page.content()
        print(html[:2000])
        
        print("\n\n--- Browser will stay open for 30 seconds for inspection ---")
        print("Press Ctrl+C to exit early")
        
        try:
            time.sleep(30)
        except KeyboardInterrupt:
            pass
        
        browser.close()

if __name__ == "__main__":
    explore()
