"""Streamlit frontend for the INR-USD Invoice Exposure Replay project."""

from datetime import date, timedelta

import requests
import streamlit as st

# Reuse the functions you already wrote in main.py.
# Keep main.py in the same folder as this file.
from main import calculate_cost, get_exchange_rate


st.set_page_config(
    page_title="INR–USD Invoice Exposure Replay",
    page_icon="💱",
    layout="wide",
)


def show_scenario(title, requested_date, effective_date, rate, cost, budget):
    """Display one historical payment-date scenario."""
    with st.container(border=True):
        st.subheader(title)
        st.metric("Invoice cost", f"₹{cost:,.2f}")
        st.write(f"**Exchange rate:** ₹{rate:,.2f} per USD")
        st.write(f"**Requested payment date:** {requested_date.isoformat()}")
        st.write(f"**Effective rate date:** {effective_date}")

        if requested_date.isoformat() != effective_date:
            st.warning(
                f"No observation was returned for {requested_date.isoformat()}. "
                f"This scenario uses the latest available observation on "
                f"{effective_date}."
            )
        else:
            st.success("A rate observation is available for the requested date.")

        budget_difference = budget - cost
        if budget_difference > 0:
            st.success(f"₹{budget_difference:,.2f} remains within your budget.")
        elif budget_difference < 0:
            st.error(f"₹{abs(budget_difference):,.2f} over budget.")
        else:
            st.info("The invoice cost exactly matches your budget.")


st.title("💱 INR–USD Invoice Exposure Replay")
st.caption(
    "Replay the rupee cost of the same USD invoice on two historical dates. "
    "See how exchange-rate movements affect your budget."
)

st.info(
    "Enter one USD invoice, two different historical payment dates, and your INR budget. "
    "The app retrieves the historical INR-per-USD rate for each date."
)

with st.form("invoice_replay_form"):
    st.subheader("Invoice details")
    left, right = st.columns(2)

    with left:
        invoice_amount = st.number_input(
            "Invoice amount (USD)",
            min_value=0.01,
            value=1000.00,
            step=100.00,
            format="%.2f",
            help="Enter the supplier invoice amount in US dollars.",
        )

    with right:
        budget = st.number_input(
            "Available budget (INR)",
            min_value=0.01,
            value=90000.00,
            step=1000.00,
            format="%.2f",
            help="Enter the maximum rupee amount available for this invoice.",
        )

    st.subheader("Compare payment dates")
    today = date.today()
    date_left, date_right = st.columns(2)

    with date_left:
        payment_date_1 = st.date_input(
            "Payment date 1",
            value=today - timedelta(days=14),
            max_value=today,
            help="Choose the first historical payment date.",
        )

    with date_right:
        payment_date_2 = st.date_input(
            "Payment date 2",
            value=today - timedelta(days=7),
            max_value=today,
            help="Choose a different historical payment date.",
        )

    submitted = st.form_submit_button("Replay invoice exposure", type="primary")

if submitted:
    if payment_date_1 == payment_date_2:
        st.error("Choose two different payment dates before comparing.")
        st.stop()

    with st.spinner("Fetching historical exchange rates..."):
        try:
            effective_date_1, rate_1 = get_exchange_rate(payment_date_1)
            effective_date_2, rate_2 = get_exchange_rate(payment_date_2)
        except requests.exceptions.RequestException as error:
            st.error(f"Could not reach the exchange-rate service. Please try again. Details: {error}")
            st.stop()
        except (ValueError, KeyError, TypeError) as error:
            st.error(
                "A usable historical rate was not found for one of those dates. "
                f"Check the dates and try again. Details: {error}"
            )
            st.stop()

    # Use your existing backend calculation function for both scenarios.
    cost_1 = calculate_cost(invoice_amount, rate_1)
    cost_2 = calculate_cost(invoice_amount, rate_2)
    cost_difference = abs(cost_1 - cost_2)

    st.divider()
    st.header("Historical replay results")
    scenario_1, scenario_2 = st.columns(2)

    with scenario_1:
        show_scenario(
            "Scenario 1",
            payment_date_1,
            effective_date_1,
            rate_1,
            cost_1,
            budget,
        )

    with scenario_2:
        show_scenario(
            "Scenario 2",
            payment_date_2,
            effective_date_2,
            rate_2,
            cost_2,
            budget,
        )

    st.subheader("Cost comparison")
    metric_left, metric_right = st.columns(2)
    with metric_left:
        st.metric("Difference in INR cost", f"₹{cost_difference:,.2f}")
    with metric_right:
        st.metric("Invoice amount", f"${invoice_amount:,.2f}")

    if cost_1 < cost_2:
        st.success(
            f"Scenario 1 has the lower historical INR cost by ₹{cost_difference:,.2f}."
        )
    elif cost_2 < cost_1:
        st.success(
            f"Scenario 2 has the lower historical INR cost by ₹{cost_difference:,.2f}."
        )
    else:
        st.info("Both dates produce the same INR invoice cost.")

    st.caption(
        "Exchange-rate source: Frankfurter API. These are reference rates, "
        "not a bank's guaranteed remittance or card-conversion quote."
    )

else:
    st.caption("Your comparison results will appear here after you submit the form.")
