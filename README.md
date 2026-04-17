Live Revenue Pulse Dashboard

This is a real-time sales monitoring dashboard built using Streamlit and MySQL.

Features:
- Live sales data auto-refresh (30 seconds)
- Total Revenue and Orders KPIs
- City-wise filter
- Weather impact alerts (Rain / Heat)
- Command-center style UI

Tech Stack:
- Python
- Streamlit
- MySQL
- Pandas
- SQLAlchemy

How to Run:
1. Install Python 3.9+
2. Install packages:
   pip install -r requirements.txt
3. Update DB credentials inside app.py
4. Run:
   python -m streamlit run app.py