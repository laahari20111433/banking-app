import streamlit as st
import sqlite3
import pandas as pd

st.title("Core Banking System")
menu = st.sidebar.selectbox("Menu", ["Customer Add", "Account Open", "Deposit", "Withdraw", "Transfer", "Balance Check"])

conn = sqlite3.connect("banking.db", check_same_thread=False)
c = conn.cursor()
c.execute("CREATE TABLE IF NOT EXISTS customers (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, phone TEXT, email TEXT)")
c.execute("CREATE TABLE IF NOT EXISTS accounts (acc_no INTEGER PRIMARY KEY AUTOINCREMENT, customer_id INTEGER, balance REAL DEFAULT 0)")
c.execute("CREATE TABLE IF NOT EXISTS transactions (id INTEGER PRIMARY KEY AUTOINCREMENT, acc_no INTEGER, type TEXT, amount REAL)")
conn.commit()

if menu == "Customer Add":
    st.header("Customer Add")
    name = st.text_input("Name")
    phone = st.text_input("Phone")
    email = st.text_input("Email")
    if st.button("Add"):
        if name and phone:
            c.execute("INSERT INTO customers (name, phone, email) VALUES (?,?,?)", (name, phone, email))
            conn.commit()
            st.success("Customer Added Successfully!")
        else:
            st.warning("Please enter Name and Phone")

if menu == "Account Open":
    st.header("Account Open")
    df = pd.read_sql("SELECT * FROM customers", conn)
    if len(df) > 0:
        cust = st.selectbox("Select Customer ID", df["id"].tolist())
        if st.button("Create Account"):
            c.execute("INSERT INTO accounts (customer_id, balance) VALUES (?,0)", (cust,))
            conn.commit()
            st.success("Account Created Successfully!")
    else:
        st.info("Please add customer first")

if menu == "Deposit":
    st.header("Deposit")
    df = pd.read_sql("SELECT * FROM accounts", conn)
    if len(df) > 0:
        acc = st.selectbox("Account No", df["acc_no"].tolist())
        amt = st.number_input("Amount", min_value=0.0)
        if st.button("Deposit"):
            c.execute("UPDATE accounts SET balance = balance + ? WHERE acc_no=?", (amt, acc))
            c.execute("INSERT INTO transactions (acc_no, type, amount) VALUES (?,?,?)", (acc, "Deposit", amt))
            conn.commit()
            st.success("Deposit Successful!")
    else:
        st.info("Please create account first")

if menu == "Withdraw":
    st.header("Withdraw")
    df = pd.read_sql("SELECT * FROM accounts", conn)
    if len(df) > 0:
        acc = st.selectbox("Account No", df["acc_no"].tolist())
        amt = st.number_input("Amount", min_value=0.0)
        if st.button("Withdraw"):
            c.execute("UPDATE accounts SET balance = balance - ? WHERE acc_no=?", (amt, acc))
            c.execute("INSERT INTO transactions (acc_no, type, amount) VALUES (?,?,?)", (acc, "Withdraw", amt))
            conn.commit()
            st.success("Withdraw Successful!")
    else:
        st.info("Please create account first")

if menu == "Transfer":
    st.header("Transfer")
    df = pd.read_sql("SELECT * FROM accounts", conn)
    if len(df) >= 2:
        from_acc = st.selectbox("From Account", df["acc_no"].tolist())
        to_acc = st.selectbox("To Account", df["acc_no"].tolist())
        amt = st.number_input("Amount", min_value=0.0)
        if st.button("Transfer"):
            c.execute("UPDATE accounts SET balance = balance - ? WHERE acc_no=?", (amt, from_acc))
            c.execute("UPDATE accounts SET balance = balance + ? WHERE acc_no=?", (amt, to_acc))
            c.execute("INSERT INTO transactions (acc_no, type, amount) VALUES (?,?,?)", (from_acc, "Transfer Out", amt))
            c.execute("INSERT INTO transactions (acc_no, type, amount) VALUES (?,?,?)", (to_acc, "Transfer In", amt))
            conn.commit()
            st.success("Transfer Successful!")
    else:
        st.info("Need 2 accounts for transfer")

if menu == "Balance Check":
    st.header("Balance Check")
    df = pd.read_sql("SELECT * FROM accounts", conn)
    st.dataframe(df, use_container_width=True)
    df2 = pd.read_sql("SELECT * FROM customers", conn)
    st.subheader("Customers")
    st.dataframe(df2, use_container_width=True)
