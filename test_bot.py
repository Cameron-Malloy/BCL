#!/usr/bin/env python3
"""
Quick test of the ClubMash bot - runs 10 iterations to verify it works
"""

from clubmash_bot import ClubMashBot

print("Running quick bot test (10 iterations)...")
print("This will open a browser window - watch to verify behavior.\n")

bot = ClubMashBot(headless=False)
bot.run(max_iterations=10)
