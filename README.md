# INR–USD Invoice Exposure Replay

A historical simulator for an Indian small business that needs to pay a supplier in US dollars. Enter a USD invoice amount, two historical payment dates, and an INR budget to compare the rupee cost under the exchange rate observed for each date.

## Features

- Accepts a USD invoice amount, two different historical dates, and an INR budget.
- Retrieves historical USD-to-INR rates from the Frankfurter API.
- Converts the same invoice amount into INR for both scenarios.
- Shows the requested date and the effective rate observation date.
- Displays whether each scenario is within or above the entered budget.
- Compares the difference in rupee cost between the two scenarios.
- Uses the backend functions in `main.py` rather than duplicating the conversion logic.

## Project files

```text
invoice-exposure-replay/
├── app.py             # Streamlit frontend
├── main.py            # Existing Python backend
├── requirements.txt   # Python dependencies
└── README.md          # Project documentation
```

**Important:** Keep your existing `main.py` in the same directory as `app.py`. This frontend imports `get_exchange_rate()` and `calculate_cost()` from it.

## Run locally

Use Python 3.10 or later. Open a terminal in the project directory and run:

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

Streamlit will print a local URL, usually `http://localhost:8501`. Open it in your browser.

## Missing-date policy

The backend currently searches the requested date and the preceding 14 calendar days. If the requested date has no published observation (for example, a weekend), it uses the latest observation returned within that window. The interface displays both the requested date and the effective observation date so the fallback is visible.

If no observation is found within the backend's lookback window, the app displays an error rather than inventing a rate.

## Rate source and limitations

Historical rates are retrieved from [Frankfurter](https://frankfurter.dev/). Frankfurter provides reference exchange rates. They are useful for historical comparison, but they are not necessarily the exact rate, spread, fee, or amount a bank or remittance provider would apply to an actual payment. This project is an educational/hackathon simulator, not accounting, tax, or financial advice.

## Deploy on Streamlit Community Cloud

1. Create a GitHub repository for this project.
2. Upload `app.py`, your existing `main.py`, `requirements.txt`, and `README.md` to the repository's root folder.
3. Open [Streamlit Community Cloud](https://share.streamlit.io/) and sign in using GitHub.
4. Choose **Create app**.
5. Select your repository, the `main` branch, and `app.py` as the main file.
6. Select **Deploy**. Streamlit installs the packages listed in `requirements.txt` and gives you a public `streamlit.app` URL.

Whenever you push later changes to the connected GitHub repository, Community Cloud can redeploy the app.

## Run the demo

Choose two different past dates. To demonstrate the fallback, choose a weekend or another date with no published observation and check that the effective rate date shown by the app is earlier than the requested date. Use an INR budget between the two scenario costs to demonstrate one scenario fitting the budget while the other exceeds it.
