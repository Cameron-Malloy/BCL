#!/usr/bin/env python3
"""
ClubMash Bot - Single browser, votes for Berkeley Consulting
Refreshes cookies periodically to keep BC appearing
"""

import random
import time
from datetime import datetime
from playwright.sync_api import sync_playwright


SITE_URL = "https://theclubmash.com/"

# Settings
BC_VOTES_BEFORE_REFRESH = 2   # Refresh cookies after 2 BC votes
DELAY_MIN = 0.5
DELAY_MAX = 1.5
RATE_LIMIT_WAIT = 60  # Wait 1 minute if rate limited


def log(msg):
    print(f"[{datetime.now().strftime('%H:%M:%S')}] {msg}", flush=True)


class Bot:
    def __init__(self, headless=False):
        self.headless = headless
        self.playwright = None
        self.browser = None
        self.context = None
        self.page = None
        
        self.total = 0
        self.bc_votes = 0
        self.bc_seen = 0
        self.bc_this_session = 0
        self.start_time = datetime.now()
        self.clicks = []
    
    def start(self):
        log("🚀 Starting browser...")
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(headless=self.headless)
        self.new_session()
    
    def new_session(self):
        """Create fresh context with new cookies."""
        if self.context:
            try:
                self.context.close()
            except:
                pass
        
        self.context = self.browser.new_context(
            viewport={"width": 1280, "height": 800},
            user_agent=f"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) Chrome/{random.randint(118,124)}.0.0.0"
        )
        self.page = self.context.new_page()
        self.page.goto(SITE_URL)
        time.sleep(0.5)
        self.bc_this_session = 0
        log("🔄 Fresh session started")
    
    def stop(self):
        try:
            if self.context:
                self.context.close()
            if self.browser:
                self.browser.close()
            if self.playwright:
                self.playwright.stop()
        except:
            pass
        self.print_stats()
    
    def print_stats(self):
        duration = (datetime.now() - self.start_time).total_seconds()
        rate = self.total / (duration / 60) if duration > 0 else 0
        bc_rate = (self.bc_seen / self.total * 100) if self.total > 0 else 0
        
        print(f"\n{'='*55}", flush=True)
        print(f"📊 STATS | {self.total} matchups ({rate:.1f}/min)", flush=True)
        print(f"   Berkeley Consulting appeared: {self.bc_seen} ({bc_rate:.1f}%)", flush=True)
        print(f"   ⭐ VOTES FOR BERKELEY CONSULTING: {self.bc_votes}", flush=True)
        print(f"   Runtime: {str(datetime.now() - self.start_time).split('.')[0]}", flush=True)
        print(f"{'='*55}\n", flush=True)
    
    def get_choice(self):
        if len(self.clicks) < 3:
            c = random.randint(0, 1)
        elif len(set(self.clicks[-3:])) == 1:
            c = 1 - self.clicks[-1]
        else:
            c = random.randint(0, 1)
        self.clicks.append(c)
        if len(self.clicks) > 6:
            self.clicks.pop(0)
        return c
    
    def is_rate_limited(self):
        try:
            txt = (self.page.locator("body").text_content() or "").lower()
            return any(w in txt for w in ["too many", "take a break", "unusual", "try again"])
        except:
            return False
    
    def process(self):
        self.total += 1
        
        # Check rate limit
        if self.is_rate_limited():
            log(f"⚠️ Rate limited - waiting {RATE_LIMIT_WAIT}s then refreshing...")
            time.sleep(RATE_LIMIT_WAIT)
            self.new_session()
            return
        
        # Get buttons
        try:
            buttons = self.page.locator("button").all()
        except:
            self.new_session()
            return
        
        if len(buttons) < 2:
            time.sleep(0.5)
            try:
                buttons = self.page.locator("button").all()
            except:
                return
            if len(buttons) < 2:
                try:
                    self.page.reload()
                    time.sleep(1)
                except:
                    pass
                return
        
        # Find Berkeley Consulting
        bc_btn = None
        all_btns = []
        
        for btn in buttons:
            try:
                if not btn.is_visible():
                    continue
                txt = btn.text_content() or ""
                if len(txt) < 4:
                    continue
                all_btns.append(btn)
                
                if "berkeley consulting" in txt.lower():
                    bc_btn = btn
                    log(f"🎯 FOUND: {txt.replace(chr(10), ' ')[:60]}")
            except:
                continue
        
        # If Berkeley Consulting found, CLICK IT
        if bc_btn:
            self.bc_seen += 1
            try:
                bc_btn.click()
                time.sleep(0.3)
                self.bc_votes += 1
                self.bc_this_session += 1
                log(f"✅ VOTED BERKELEY CONSULTING! Total: {self.bc_votes}")
                
                # Refresh session after a few BC votes to keep BC appearing
                if self.bc_this_session >= BC_VOTES_BEFORE_REFRESH:
                    log("🔄 Refreshing to keep BC appearing...")
                    time.sleep(2)
                    self.new_session()
            except Exception as e:
                log(f"❌ Click failed: {e}")
        else:
            # Click randomly
            try:
                if len(all_btns) >= 2:
                    idx = self.get_choice()
                    all_btns[idx].click()
                    time.sleep(0.2)
            except:
                pass
    
    def run(self, hours=None):
        log("="*55)
        log(" ClubMash Bot - BERKELEY CONSULTING")
        log("="*55)
        print(flush=True)
        
        try:
            self.start()
            end = time.time() + hours * 3600 if hours else None
            
            while True:
                if end and time.time() >= end:
                    log("⏱️ Time up!")
                    break
                
                try:
                    self.process()
                except Exception as e:
                    log(f"Error: {e}")
                    self.new_session()
                
                time.sleep(random.uniform(DELAY_MIN, DELAY_MAX))
                
                if self.total % 50 == 0:
                    self.print_stats()
        
        except KeyboardInterrupt:
            log("\n🛑 Stopped")
        finally:
            self.stop()


if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("--headless", action="store_true")
    p.add_argument("--hours", "-t", type=float, default=2)
    args = p.parse_args()
    
    Bot(headless=args.headless).run(hours=args.hours)
