# ClubMash Bot - Berkeley Consulting Voter

A Python bot that automatically votes for Berkeley Consulting on [theclubmash.com](https://theclubmash.com/).

## Strategy

The bot uses several strategies to maximize votes while avoiding rate limits:

1. **Targeted Voting**: Only votes when Berkeley Consulting appears in a matchup
2. **Human-like Delays**: Random delays (2-5 seconds) between actions
3. **Rate Limit Avoidance**: Takes a 65-90 second break after every 4-5 votes
4. **Warning Detection**: Automatically detects and handles warning popups
5. **Graceful Skipping**: When BCL isn't in the matchup, clicks randomly to proceed

## Setup

### 1. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 2. Install Playwright browsers

```bash
playwright install chromium
```

## Usage

### Basic Usage (with visible browser)

```bash
python clubmash_bot.py
```

### Headless Mode (no visible browser)

```bash
python clubmash_bot.py --headless
```

### Limited Iterations

```bash
python clubmash_bot.py --iterations 100
```

### Stop the Bot

Press `Ctrl+C` to stop gracefully. The bot will print final statistics.

## Configuration

You can adjust these settings in `clubmash_bot.py`:

| Setting | Default | Description |
|---------|---------|-------------|
| `MIN_DELAY_BETWEEN_VOTES` | 2.0s | Minimum wait between votes |
| `MAX_DELAY_BETWEEN_VOTES` | 5.0s | Maximum wait between votes |
| `VOTES_BEFORE_LONG_PAUSE` | 4 | Votes before taking a break |
| `LONG_PAUSE_MIN` | 65s | Minimum break duration |
| `LONG_PAUSE_MAX` | 90s | Maximum break duration |
| `WARNING_WAIT_TIME` | 70s | Wait time when warning detected |

## Statistics

The bot tracks and reports:
- Total matchups processed
- Berkeley Consulting appearances
- Votes cast for BCL
- Matchups skipped (BCL not present)
- Warnings/rate limits encountered
- Session duration

## Tips for Best Results

1. **Run during off-peak hours** - Less competition means faster rank improvement
2. **Be patient** - The bot is designed to go slow to avoid detection
3. **Monitor occasionally** - Check that it's working correctly
4. **Multiple sessions** - Run in short bursts rather than marathon sessions

## Disclaimer

This bot is for educational/experimental purposes on a site that encourages coding experiments.
