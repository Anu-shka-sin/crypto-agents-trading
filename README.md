# 🚀 Crypto Agents Trading System

A modular multi-agent backend system that predicts short-term crypto movements and applies risk management strategies.

## 🧠 Architecture
- Search Agent → Finds prediction markets (Polymarket, Kalshi)
- Data Agent → Fetches crypto data (Binance API / Apify)
- Prediction Agent → Predicts next move (momentum-based / Kronos-ready)
- Risk Agent → Applies Kelly Criterion
- Feedback Agent → Improves strategy

## ⚙️ Tech Stack
- Python
- Hermes Agent Framework
- Binance API / Apify
- NumPy, Pandas

## ▶️ How to Run

```bash
pip install -r requirements.txt
python main.py