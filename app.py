
import streamlit as st

# --------------------------------------------------
# RENTAL REAL ESTATE CALCULATOR (Malayisa)
# --------------------------------------------------

st.set_page_config(
    page_title="Rental Real Estate Calculator (Malayisa)",
    page_icon="🏠",
    layout="wide"
)

st.title("Naveed Ahmed Khatri - M152520004")

st.header("🏠 Rental Real Estate Calculator")

st.caption("Adjust the property inputs and view your results instantly.")

# --------------------------------------------------
# TWO-COLUMN DASHBOARD
# --------------------------------------------------

left_column, right_column = st.columns([1, 1.4], gap="large")

# --------------------------------------------------
# LEFT COLUMN: PROPERTY INPUTS
# --------------------------------------------------

with left_column:

    st.subheader("📋 Property Inputs")

    house_price = st.slider(
        "House Price (RM)",
        min_value=50000,
        max_value=1000000,
        value=300000,
        step=5000,
        format="RM %d"
    )

    monthly_rent = st.slider(
        "Monthly Rent (RM)",
        min_value=0,
        max_value=10000,
        value=2000,
        step=100,
        format="RM %d"
    )

    down_payment = st.slider(
        "Down Payment (RM)",
        min_value=0,
        max_value=house_price,
        value=min(60000, house_price),
        step=1000,
        format="RM %d"
    )

    loan_term = st.slider(
        "Loan Term (Years)",
        min_value=1,
        max_value=40,
        value=30,
        step=1
    )

    annual_interest = st.slider(
        "Annual Interest (%)",
        min_value=0.0,
        max_value=15.0,
        value=4.5,
        step=0.1,
        format="%.1f%%"
    )

    monthly_taxes = st.slider(
        "Monthly Taxes (RM)",
        min_value=0,
        max_value=2000,
        value=200,
        step=10,
        format="RM %d"
    )

# --------------------------------------------------
# CALCULATIONS
# --------------------------------------------------

principal = house_price - down_payment

down_payment_percentage = (
    down_payment / house_price
) * 100

rent_to_value = (
    monthly_rent / house_price
) * 100

annual_gross_rental = monthly_rent * 12

monthly_interest = (annual_interest / 100) / 12

number_of_payments = loan_term * 12

# Mortgage payment calculation
if monthly_interest == 0:
    monthly_mortgage = principal / number_of_payments
else:
    monthly_mortgage = (
        principal
        * monthly_interest
        / (1 - (1 + monthly_interest) ** -number_of_payments)
    )

annual_profit = annual_gross_rental - (
    (monthly_mortgage + monthly_taxes) * 12
)

# --------------------------------------------------
# RIGHT COLUMN: CALCULATED OUTPUTS
# --------------------------------------------------

with right_column:

    st.subheader("📊 Calculated Results")

    st.metric(
        "House Price",
        f"RM {house_price:,.2f}"
    )

    st.metric(
        "Down Payment",
        f"RM {down_payment:,.2f}",
        f"{down_payment_percentage:.2f}% of house price"
    )

    st.metric(
        "Principal (Loan Amount)",
        f"RM {principal:,.2f}"
    )

    st.metric(
        "Monthly Rent-to-Value",
        f"{rent_to_value:.2f}%"
    )

    st.metric(
        "Annual Gross Rental",
        f"RM {annual_gross_rental:,.2f}"
    )

    st.metric(
        "Monthly Mortgage",
        f"RM {monthly_mortgage:,.2f}"
    )

    st.metric(
        "Annual Profit",
        f"RM {annual_profit:,.2f}",
        delta_color="normal"
    )

# --------------------------------------------------
# FOOTNOTE
# --------------------------------------------------

st.divider()

st.caption(
    "Note: Annual profit is calculated after deducting "
    "monthly mortgage payments and monthly taxes. "
    "Other expenses are not included."
)