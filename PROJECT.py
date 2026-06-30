import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------------------------------------------
# Page Settings
# ---------------------------------------------------
st.set_page_config(
    page_title=" Tourism Dashboard",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 Indian Tourism Development Dashboard")
st.markdown("Analyze tourism data with interactive charts and filters.")

# ---------------------------------------------------
# Upload CSV File
# ---------------------------------------------------
uploaded_file = st.file_uploader(
    "Upload your Tourism CSV File",
    type=["csv"]
)

if uploaded_file is not None:

    # Read CSV
    df = pd.read_csv("Indian_Tourism_project.csv")

    st.success("Dataset Loaded Successfully!")

    # ---------------------------------------------------
    # Sidebar Filters
    # ---------------------------------------------------
    st.sidebar.header("Filters")

    state = st.sidebar.multiselect(
        "Select State",
        options=sorted(df["State"].unique()),
        default=sorted(df["State"].unique())
    )

    year = st.sidebar.multiselect(
        "Select Year",
        options=sorted(df["Year"].unique()),
        default=sorted(df["Year"].unique())
    )

    category = st.sidebar.multiselect(
        "Select Category",
        options=sorted(df["Category"].unique()),
        default=sorted(df["Category"].unique())
    )

    filtered = df[
        (df["State"].isin(state)) &
        (df["Year"].isin(year)) &
        (df["Category"].isin(category))
    ]

    # ---------------------------------------------------
    # KPI Cards
    # ---------------------------------------------------
    st.subheader("Tourism Summary")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Domestic Visitors",
        f"{filtered['Domestic_Visitors'].sum():,}"
    )

    c2.metric(
        "Foreign Visitors",
        f"{filtered['Foreign_Visitors'].sum():,}"
    )

    c3.metric(
        "Revenue",
        f"₹{filtered['Revenue_INR'].sum():,.0f}"
    )

    c4.metric(
        "Average Rating",
        f"{filtered['Avg_Rating'].mean():.2f}"
    )

    st.divider()

    # ---------------------------------------------------
    # Revenue by State
    # ---------------------------------------------------
    revenue = (
        filtered.groupby("State")["Revenue_INR"]
        .sum()
        .reset_index()
    )

    fig1 = px.bar(
        revenue,
        x="State",
        y="Revenue_INR",
        color="Revenue_INR",
        title="Revenue by State"
    )

    st.plotly_chart(fig1, use_container_width=True)

    # ---------------------------------------------------
    # Monthly Trend
    # ---------------------------------------------------
    month_order = [
        "Jan","Feb","Mar","Apr","May","Jun",
        "Jul","Aug","Sep","Oct","Nov","Dec"
    ]

    filtered["Month"] = pd.Categorical(
        filtered["Month"],
        categories=month_order,
        ordered=True
    )

    monthly = (
        filtered.groupby("Month")["Domestic_Visitors"]
        .sum()
        .reset_index()
    )

    fig2 = px.line(
        monthly,
        x="Month",
        y="Domestic_Visitors",
        markers=True,
        title="Monthly Tourist Trend"
    )

    st.plotly_chart(fig2, use_container_width=True)

    # ---------------------------------------------------
    # Category Distribution
    # ---------------------------------------------------
    cat = (
        filtered.groupby("Category")["Domestic_Visitors"]
        .sum()
        .reset_index()
    )

    fig3 = px.pie(
        cat,
        values="Domestic_Visitors",
        names="Category",
        title="Tourism Category Distribution"
    )

    st.plotly_chart(fig3, use_container_width=True)

    # ---------------------------------------------------
    # Average Rating
    # ---------------------------------------------------
    rating = (
        filtered.groupby("State")["Avg_Rating"]
        .mean()
        .reset_index()
    )

    fig4 = px.bar(
        rating,
        x="State",
        y="Avg_Rating",
        color="Avg_Rating",
        title="Average Rating by State"
    )

    st.plotly_chart(fig4, use_container_width=True)

    # ---------------------------------------------------
    # Hotel Occupancy
    # ---------------------------------------------------
    hotel = (
        filtered.groupby("State")["Hotel_Occupancy_%"]
        .mean()
        .reset_index()
    )

    fig5 = px.bar(
        hotel,
        x="State",
        y="Hotel_Occupancy_%",
        color="Hotel_Occupancy_%",
        title="Average Hotel Occupancy"
    )

    st.plotly_chart(fig5, use_container_width=True)

    # ---------------------------------------------------
    # Revenue vs Rating
    # ---------------------------------------------------
    fig6 = px.scatter(
        filtered,
        x="Avg_Rating",
        y="Revenue_INR",
        color="Category",
        size="Domestic_Visitors",
        hover_name="Place",
        title="Revenue vs Rating"
    )

    st.plotly_chart(fig6, use_container_width=True)

    # ---------------------------------------------------
    # Top 10 Tourist Places
    # ---------------------------------------------------
    top = (
        filtered.groupby("Place")["Domestic_Visitors"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig7 = px.bar(
        top,
        x="Place",
        y="Domestic_Visitors",
        color="Domestic_Visitors",
        title="Top 10 Tourist Places"
    )

    st.plotly_chart(fig7, use_container_width=True)

    # ---------------------------------------------------
    # Data Table
    # ---------------------------------------------------
    st.subheader("Filtered Dataset")
    st.dataframe(filtered, use_container_width=True)

else:
    st.info("Please upload a CSV file to begin.")