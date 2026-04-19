import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/api/"

st.title("🧾 Order Management Dashboard")

# Dashboard
if st.button("View Dashboard"):
    data = requests.get(API_URL + "dashboard/").json()
    st.write("Total Orders:", data["total_orders"])
    st.write("Total Revenue:", data["total_revenue"])
    st.write("Orders per Status:", data["orders_per_status"])

# List Orders
st.subheader("All Orders")
orders = requests.get(API_URL + "orders/").json()
for order in orders:
    st.write(order)

# Add Order
st.subheader("Add New Order")
name = st.text_input("Customer Name")
phone = st.text_input("Customer Phone")
amount = st.number_input("Amount", min_value=0.0)
garment = st.text_input("Garment Type")
if st.button("Create Order"):
    payload = {
        "order_id": str(len(orders)+1),
        "customer_name": name,
        "customer_phone": phone,
        "amount": amount,
        "garment_type": garment,
        "status": "RECEIVED"
    }
    requests.post(API_URL + "orders/", json=payload)
    st.success("Order Created!")
