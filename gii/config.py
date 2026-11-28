"""GII institutional structure and transparent workforce registry."""
SYSTEMS = [
    "Command", "Data", "Quality", "Intelligence", "Forecast",
    "Risk", "History", "News", "Erbil", "Independent Audit",
]
DEPARTMENTS = [
    "Global Gold Spot", "US Federal Reserve", "US Dollar", "FX Markets",
    "Central Banks", "Inflation & CPI", "Geopolitics & Conflict", "Oil & Energy",
    "China Economy", "India Gold Demand", "US Markets", "Europe Markets",
    "Rates & Bonds", "Global Gold Demand", "Mining & Supply", "Gold ETFs",
    "Iraq Gold Market", "Erbil Gold Market", "Erbil FX Market", "Financial News",
]
# 308 branch definitions are distributed deterministically across 20 departments.
BRANCH_COUNTS = [16] * 8 + [15] * 12
AGENTS_PER_BRANCH = [6] * 156 + [5] * 152  # 1,696? See registry note below.
TOTAL_BRANCHES = sum(BRANCH_COUNTS)
# Exact institutional planning targets; these are registry slots, not 1,844 live LLMs.
PLANNED_AGENT_SLOTS = 1844
TRIAL_DAYS = 90
REPORT_TIMEZONE = "Asia/Baghdad"
REPORT_HOUR = 13
SYMBOLS = {
    "Gold spot (USD/oz)": "XAUUSD=X",
    "Gold futures (USD/oz)": "GC=F",
    "US Dollar Index": "DX-Y.NYB",
    "WTI crude (USD/barrel)": "CL=F",
    "Silver spot (USD/oz)": "SI=F",
    "EUR/USD": "EURUSD=X",
    "USD/JPY": "JPY=X",
}
# Initial verified source catalogue. Expansion to 100 requires source-by-source validation.
SOURCES = [
    ("World Gold Council", "https://www.gold.org/", "Gold research and demand"),
    ("LBMA", "https://www.lbma.org.uk/", "Bullion market standards and prices"),
    ("CME Group", "https://www.cmegroup.com/markets/metals/precious/gold.html", "Gold futures"),
    ("Federal Reserve", "https://www.federalreserve.gov/", "US monetary policy"),
    ("FRED", "https://fred.stlouisfed.org/", "Macroeconomic time series"),
    ("BLS", "https://www.bls.gov/", "US inflation and employment"),
    ("US Treasury", "https://home.treasury.gov/", "Treasury and FX data"),
    ("ECB", "https://www.ecb.europa.eu/", "European monetary policy"),
    ("Bank of England", "https://www.bankofengland.co.uk/", "UK monetary policy"),
    ("Bank of Japan", "https://www.boj.or.jp/en/", "Japan monetary policy"),
    ("People's Bank of China", "http://www.pbc.gov.cn/en/", "China monetary policy"),
    ("Reserve Bank of India", "https://www.rbi.org.in/", "India monetary policy"),
    ("IMF", "https://www.imf.org/", "Global economic data"),
    ("World Bank", "https://www.worldbank.org/", "Global development data"),
    ("IEA", "https://www.iea.org/", "Energy markets"),
    ("EIA", "https://www.eia.gov/", "Oil and energy statistics"),
    ("OPEC", "https://www.opec.org/", "Oil market reports"),
    ("USGS", "https://www.usgs.gov/", "Mineral supply data"),
    ("Yahoo Finance", "https://finance.yahoo.com/", "Indicative market quotes"),
    ("Erbil Goldsmiths Syndicate", "", "Local gold prices; source endpoint/contact pending verification"),
]
