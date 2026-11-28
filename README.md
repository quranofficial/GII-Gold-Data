# 🟡 GII – Gold Data

**Global Gold Intelligence** — a research and monitoring platform for global gold markets and the Erbil/Iraq local market.

> Research and information only. Not investment advice or a buy/sell signal.

## Current foundation
- Streamlit dashboard with a dark gold visual identity and Sorani Kurdish interface.
- Indicative global market snapshot and historical XAU/USD chart (Yahoo Finance adapter).
- Erbil local quote register with source, unit, and timestamp; no fabricated local prices.
- Institutional taxonomy: 10 systems and 20 departments, with 308 planned branch slots.
- 1,844 planned agent registry slots are an architecture target, **not** 1,844 independently running AI models.
- Forecast and audit page reserved until reproducible out-of-sample validation is implemented.
- Daily 13:00 Asia/Baghdad GitHub Actions report; optional Telegram delivery.

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
streamlit run app.py
```

## GitHub Actions secrets
Add these repository secrets to enable Telegram delivery:
- `TELEGRAM_BOT_TOKEN`
- `TELEGRAM_CHAT_ID`

Without these secrets, the workflow still runs and prints the report in its logs.

## Data integrity rules
1. Every quote must carry a source and observation timestamp.
2. Local Erbil prices are manual until a reliable syndicate feed is verified.
3. Market quotes may be delayed and can fail; unavailable data is shown as unavailable.
4. Forecasts must be evaluated against later observed prices. No accuracy percentage is claimed before sufficient out-of-sample results exist.
5. The initial source catalogue is deliberately limited to identified sources. The 100-source target is reached only after each source is checked for authenticity, access, licensing, and update frequency.

## Trial
The 90-day evaluation period begins when the operator records the production launch date. No trial start date is fabricated in this repository.
