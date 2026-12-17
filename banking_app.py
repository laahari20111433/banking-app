import streamlit as st
import mysql.connector

def get_con():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Root",
        database="CoreBankingDB"
    )

st.title("Core Banking System")
menu = st.sidebar.selectbox("Menu", ["Customer Add", "Account Open", "Deposit", "Withdraw", "Transfer", "Balance Check"])

if menu == "Customer Add":
    st.header("Customer Add")
    name = st.text_input("Name")
    phone = st.text_input("Phone")
    email = st.text_input("Email")
    if st.button("Add"):
        con = get_con()
        cur = con.cursor()
        cur.execute("INSERT INTO Customers (FullName, Phone, Email) VALUES (%s, %s, %s)", (name, phone, email))
        con.commit()
        st.success("Customer Added Succesfully")
        con.close()

elif menu == "Account Open":
    st.header("Account Open")
    cid = st.number_input("Customer ID", min_value=1)
    atype = st.selectbox("Account Type", ["Savings", "Current"])
    bal = st.number_input("First Deposit", min_value=0)
    pin = st.text_input("PIN")
    if st.button("Open Account"):
        con = get_con()
        cur = con.cursor()
        cur.execute("INSERT INTO Accounts (CustomerID, AccountType, Balance, PIN) VALUES (%s, %s, %s, %s)", (cid, atype, bal, pin))
        con.commit()
        st.success("Account Opened Successfully")
        con.close()

elif menu == "Deposit":
    st.header("Deposit")
    acc = st.number_input("Account No", min_value=1)
    amt = st.number_input("Deposit Amount", min_value=1)
    if st.button("Deposit"):
        con = get_con()
        cur = con.cursor()
        cur.execute("UPDATE Accounts SET Balance = Balance + %s WHERE AccountNo = %s", (amt, acc))
        con.commit()
        st.success("Deposit Successful")
        con.close()

elif menu == "Withdraw":
    st.header("Withdraw")
    acc = st.number_input("Account No", min_value=1)
    amt = st.number_input("Withdraw Amount", min_value=1)
    if st.button("Withdraw"):
        con = get_con()
        cur = con.cursor()
        cur.execute("SELECT Balance FROM Accounts WHERE AccountNo = %s", (acc,))
        bal = cur.fetchone()[0]
        if bal < amt:
            st.error("Insuffcient Balance")
        else:
            cur.execute("UPDATE Accounts SET Balance = Balance - %s WHERE AccountNo = %s", (amt, acc))
            con.commit()
            st.success("Withdraw Successful")
        con.close()

elif menu == "Transfer":
    st.header("Transfer")
    from_acc = st.number_input("From Account No", min_value=1)
    to_acc = st.number_input("To Account No", min_value=1)
    amt = st.number_input("Transfer Account", min_value=1)
    if st.button("Transfer"):
        con = get_con()
        cur = con.cursor()
        cur.execute("UPDATE Accounts SET Balance = Balance - %s WHERE AccountNo = %s", (amt, from_acc))
        cur.execute("UPDATE Accounts SET Balance = Balance + %s WHERE AccountNo = %s", (amt, to_acc))
        con.commit()
        st.success("Transfer Successful")
        con.close()

elif menu == "Balance Check":
    st.header("Balance Check")
    acc = st.number_input("Account No", min_value=1)
    if st.button("Check"):
        con = get_con()
        cur = con.cursor()
        cur.execute("SELECT c.FullName, a.Balance FROM Customers c JOIN Accounts a ON c.CustomerID = a.CustomerID WHERE a.AccountNo = %s", (acc,))
        data = cur.fetchone()
        if data:
            st.write("Name:", data[0])
            st.write("Balance:", data[1])
        else:
            st.error("Account Not Found")
        con.close()