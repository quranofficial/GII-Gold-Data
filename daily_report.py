"""Daily Telegram market summary. Requires TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID secrets."""
import os
import requests
from gii.market_data import fetch_market_snapshot
from gii.news import fetch_news

def main():
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    chat_id = os.getenv("TELEGRAM_CHAT_ID")
    if not token or not chat_id:
        print("Telegram secrets not configured; report will be printed only.")
    df = fetch_market_snapshot(period="5d", interval="1d")
    lines = ["🟡 GII – Gold Data | Daily market brief", "Indicative market data:"]
    for _, r in df.iterrows():
        if r["price"] is None or str(r["price"]) == "nan":
            lines.append(f"• {r['market']}: unavailable")
        else:
            delta = f" ({r['change_pct']:+.2f}%)" if r["change_pct"] is not None else ""
            lines.append(f"• {r['market']}: {r['price']:,.2f}{delta}")
    lines.append("")
    lines.append("Top gold-related headlines:")
    for item in fetch_news(limit_per_feed=2)[:6]:
        lines.append("• " + item["title"] + " — " + item["url"])
    lines.append("Research information only — not investment advice.")
    message = "\n".join(lines)
    print(message)
    if token and chat_id:
        response = requests.post(
            f"https://api.telegram.org/bot{token}/sendMessage",
            json={"chat_id": chat_id, "text": message},
            timeout=20,
        )
        response.raise_for_status()

if __name__ == "__main__":
    main()
