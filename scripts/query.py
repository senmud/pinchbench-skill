import requests
import json
import sys
from datetime import datetime

def fetch_rankings(official=True):
    url = f"https://api.pinchbench.com/api/leaderboard?official={str(official).lower()}"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error fetching data: {e}")
        return None

def display_rankings(data, limit=10):
    if not data or "leaderboard" not in data:
        print("No data available.")
        return

    leaderboard = data["leaderboard"]
    print(f"\n🦞 PinchBench Leaderboard (Top {limit})")
    print(f"{'Rank':<5} {'Model':<35} {'Score':<10} {'Cost':<10} {'Last Updated'}")
    print("-" * 80)

    for i, entry in enumerate(leaderboard[:limit]):
        rank = i + 1
        model = entry["model"]
        score = f"{entry['best_score_percentage']:.1%}"
        cost = f"${entry['average_cost_usd']:.2f}"
        updated = entry["latest_submission"][:10]
        
        # Add lobster/crab/shrimp emojis for top 3
        emoji = ""
        if rank == 1: emoji = "🦞 "
        elif rank == 2: emoji = "🦀 "
        elif rank == 3: emoji = "🦐 "
        
        print(f"{rank:<5} {emoji}{model:<33} {score:<10} {cost:<10} {updated}")

def main():
    data = fetch_rankings()
    if data:
        display_rankings(data)

if __name__ == "__main__":
    main()
