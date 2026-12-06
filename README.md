# INR–USD Invoice Exposure Replay

A historical currency exposure simulator that helps Indian small businesses understand how exchange-rate movements affect the INR cost of USD-denominated invoices.

## Overview

An Indian business purchasing goods or services from a US supplier may have to pay an invoice in USD. Since the INR–USD exchange rate changes over time, the rupee amount required to settle the same invoice can vary depending on the payment date.

**INR–USD Invoice Exposure Replay** simulates this situation by comparing the historical INR cost of a USD invoice across two different payment dates.

Users provide:
- USD invoice amount
- Two historical payment dates
- INR budget

The application retrieves historical exchange rates, calculates the INR cost for both scenarios, and shows the difference in cost and budget impact.

## Features

- **Historical exchange-rate retrieval:** Fetches INR per USD rates for the requested dates.
- **Two-date comparison:** Compares the rupee cost of the same invoice across two historical payment scenarios.
- **Missing-rate handling:** Uses the latest available observation on or before the requested date, within a 14-calendar-day lookback window.
- **Effective date transparency:** Displays the actual observation date used when the requested date has no published rate.
- **Budget analysis:** Calculates whether each scenario stays within or exceeds the user's INR budget.
- **Cost difference:** Calculates the financial difference between the two payment scenarios.
- **Interactive interface:** Provides a Streamlit-based interface for entering invoice details and viewing results.

## How It Works

1. The user enters a USD invoice amount, two payment dates and an INR budget.
2. The backend requests historical exchange-rate observations from the Frankfurter API.
3. For each requested date, the application selects the latest available observation on or before that date.
4. The exchange rate is used to calculate the INR invoice cost.
5. Both scenarios are compared against the INR budget.
6. The application displays the exchange rate, effective observation date, invoice cost, budget difference and potential savings.

### Calculation

**INR Invoice Cost**

`Invoice Amount (USD) × Exchange Rate (INR per USD)`

**Budget Difference**

`INR Budget − INR Invoice Cost`

A positive budget difference indicates a surplus, while a negative value indicates a budget shortfall.

**Cost Difference**

`Absolute difference between the two INR invoice costs`

## Missing Observation Policy

Historical exchange rates may not be published for weekends and certain holidays.

The application handles this by searching within the preceding 14 calendar days and selecting the latest available observation on or before the requested payment date.

For example:

- Requested payment date: Sunday
- No rate published on Sunday
- Application uses the latest available preceding observation.
- Both the requested date and effective observation date are displayed.

If no observation is available within the lookback window, the application reports an error instead of inventing a rate.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend logic and calculations |
| Streamlit | Interactive frontend |
| Requests | HTTP requests to the exchange-rate API |
| Frankfurter API | Historical exchange-rate data |

### External API

**Frankfurter API**

Official website: https://www.frankfurter.app/

API endpoint used:

`https://api.frankfurter.dev/v2/rates`

The application requests:
- Base currency: USD
- Quote currency: INR
- Historical date range

Exchange rates are interpreted as INR per USD.

## Project Structure

```text
invoice-exposure-replay/
│
├── app.py
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### Requirements

- Python
- Internet connection

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd invoice-exposure-replay
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## Testing and Verification

The application should be tested against:

- Historical dates with published observations.
- Weekend dates requiring fallback observations.
- Two different payment dates.
- Invoices within and above the specified budget.
- Exact budget equality.
- API failures and unavailable observations.
- Hand-calculated INR conversions.

## Limitations

- This application is a historical simulation, not a live trading or foreign-exchange execution platform.
- Historical exchange rates do not guarantee future exchange rates.
- The selected historical observation may differ from the actual rate offered by a bank or payment provider.
- The fallback policy is limited to a 14-calendar-day lookback.
- Results depend on the availability and accuracy of the external API.

## Disclaimer

This project is intended for educational and financial-awareness purposes. It does not provide financial advice or predict future currency movements.

## Acknowledgements

- Frankfurter API for historical exchange-rate data.
- Streamlit for the interactive application framework.
- Python open-source ecosystem for backend development.

---

**Project:** INR–USD Invoice Exposure Replay  
**Category:** Historical Financial Simulation  
**Interface:** Streamlit
