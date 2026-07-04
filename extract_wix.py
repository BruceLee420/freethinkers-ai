import asyncio
import os
from playwright.async_api import async_playwright

# Absolute Paths for Rig 2
BASE_DIR = r"X:\freethinkers-ai"
OUTPUT_FILE = os.path.join(BASE_DIR, "wix_raw_extraction.txt")

async def scrape_wix_art():
    async with async_playwright() as p:
        # Headless=False so you can watch it work
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()
        
        target_url = "https://freethinkers.ai" 
        print(f"Navigating to {target_url}...")
        
        try:
            await page.goto(target_url, wait_until="networkidle", timeout=60000)
            
            print("Initiating tactical scroll and button hunt...")
            # Increased range to ensure we hit the bottom of the 160 pieces
            for _ in range(30):
                await page.keyboard.press('PageDown')
                
                # The Robot Assassin: actively hunts for your button
                try:
                    await page.click('text="Load More"', timeout=1000)
                    print("Target neutralized: Clicked 'Load More' button")
                except:
                    # Button not found on this scroll, pass silently
                    pass 
                    
                await page.wait_for_timeout(1000)

            print("Grabbing all text on the page...")
            all_text = await page.evaluate("document.body.innerText")
            
            cleaned_lines = [line.strip() for line in all_text.split('\n') if len(line.strip()) > 5]

            await browser.close()
            
            with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
                for item in cleaned_lines:
                    f.write(f"{item}\n---\n")
                    
            print(f"Extraction complete! Data safely stored at: {OUTPUT_FILE}")
            
        except Exception as e:
            print(f"An error occurred: {e}")
            await browser.close()

asyncio.run(scrape_wix_art())