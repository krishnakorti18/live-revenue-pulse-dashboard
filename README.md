# Live Revenue Pulse Dashboard

A real-time sales monitoring dashboard built with **Python, Streamlit and MySQL**. It tracks revenue and orders by city and flags weather conditions (rain and heat) that can affect sales, all in a command-center style interface.

**Live demo:** [add your Streamlit link here]

![Dashboard overview](images/dashboard-overview.png)

## Business problem
Sales teams need to see revenue as it happens and understand why a city is up or down. This dashboard refreshes automatically and shows weather impact next to sales, so a team can react quickly to rain or heat that hurts orders.

## Features
- Live sales data with auto-refresh every 30 seconds
- Total Revenue and Orders KPIs
- City-wise filter
- Weather impact alerts (Rain / Heat)
- Command-center style UI

## Tech stack
| Area | Tools |
|------|-------|
| Language | Python |
| Dashboard | Streamlit |
| Database | MySQL |
| Data handling | Pandas |
| Weather data | [add weather API or source] |

## Project structure
```
live-revenue-pulse-dashboard/
├── app.py              # Streamlit dashboard
├── requirements.txt    # Python dependencies
├── .env.example        # Required environment variables (no real values)
├── .gitignore
├── images/             # Dashboard screenshots
└── db/                 # Database schema and sample data
```

## How to run locally
1. Clone the repository
   ```bash
   git clone https://github.com/krishnakorti18/live-revenue-pulse-dashboard.git
   cd live-revenue-pulse-dashboard
   ```
2. Install the dependencies
   ```bash
   pip install -r requirements.txt
   ```
3. Create the MySQL database and tables using the script in `db/`.
4. Copy `.env.example` to `.env` and fill in your own database details.
5. Start the app
   ```bash
   streamlit run app.py
   ```

## Key insights
- [Add one finding, e.g. which city had the highest revenue]
- [Add one finding, e.g. how rain affected orders]

## Future improvements
- Add revenue forecasting
- Email or Slack alerts for sharp revenue drops
- Deploy with a hosted cloud database

## Author
**Krishna Korti**, Data Analyst
[LinkedIn](https://www.linkedin.com/in/krishna-korti-716b5319a/) | [GitHub](https://github.com/krishnakorti18)
4. Run:
   python -m streamlit run app.py
