import streamlit as st
import pandas as pd

# 1. Page Settings
st.set_page_config(page_title="Haa Meem Logistics System", layout="wide")
st.title("🚢 Haa Meem Logistics Shipment Tracker")

# 2. Data Load with Error Handling
@st.cache_data
def load_data():
    return pd.read_csv("19-5-26.csv", encoding='latin1')

try:
    df = load_data()
    
    # 3. Sidebar - Advanced Filtering
    st.sidebar.header("Filter Options")
    selected_company = st.sidebar.multiselect("Select Company", df['Company Name'].unique())
    selected_bank = st.sidebar.multiselect("Select Bank", df['Bank Name'].unique())
    
    # Filtering logic
    filtered_df = df.copy()
    if selected_company:
        filtered_df = filtered_df[filtered_df['Company Name'].isin(selected_company)]
    if selected_bank:
        filtered_df = filtered_df[filtered_df['Bank Name'].isin(selected_bank)]

    # 4. Global Search
    search_query = st.text_input("🔍 Search Anything (BL No, Item, Supplier, etc.):")
    if search_query:
        filtered_df = filtered_df[filtered_df.apply(lambda row: row.astype(str).str.contains(search_query, case=False).any(), axis=1)]

    # 5. Professional Table Display
    st.write(f"### Showing {len(filtered_df)} Shipments")
    st.dataframe(filtered_df, use_container_width=True)

    # 6. Download Button
    st.download_button("Export Results to CSV", filtered_df.to_csv(index=False), "filtered_data.csv", "text/csv")

except Exception as e:
    st.error(f"Error loading file: {e}")