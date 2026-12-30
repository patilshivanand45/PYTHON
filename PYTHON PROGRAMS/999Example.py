
import streamlit as st
import sqlite3
import hashlib
import secrets
import re
from pathlib import Path


# ---------------- DATABASE CONFIGURATION ----------------

DB_NAME = "bank.db"


def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def create_database():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS accounts (
                accountno TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                age INTEGER NOT NULL,
                email TEXT NOT NULL,
                pin_hash TEXT NOT NULL,
                balance REAL NOT NULL DEFAULT 0
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                accountno TEXT NOT NULL,
                transaction_type TEXT NOT NULL,
                amount REAL NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY(accountno) REFERENCES accounts(accountno)
            )
        """)


# ---------------- PIN SECURITY ----------------

def hash_pin(pin):
    salt = secrets.token_bytes(16)

    hashed = hashlib.pbkdf2_hmac(
        "sha256",
        pin.encode(),
        salt,
        310000
    )

    return salt.hex() + ":" + hashed.hex()


def verify_pin(pin, stored_hash):
    try:
        salt, original_hash = stored_hash.split(":")

        new_hash = hashlib.pbkdf2_hmac(
            "sha256",
            pin.encode(),
            bytes.fromhex(salt),
            310000
        )

        return secrets.compare_digest(
            new_hash.hex(),
            original_hash
        )
    except (ValueError, TypeError):
        return False


# ---------------- ACCOUNT FUNCTIONS ----------------

def generate_account_number():
    with get_connection() as conn:
        while True:
            accountno = "MAH" + str(
                secrets.randbelow(9000000000) + 1000000000
            )

            result = conn.execute(
                "SELECT accountno FROM accounts WHERE accountno=?",
                (accountno,)
            ).fetchone()

            if result is None:
                return accountno


def create_account(name, age, email, pin):

    accountno = generate_account_number()

    with get_connection() as conn:
        conn.execute("""
            INSERT INTO accounts
            (accountno, name, age, email, pin_hash, balance)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            accountno,
            name,
            age,
            email,
            hash_pin(pin),
            0
        ))

    return accountno


def authenticate(accountno, pin):

    with get_connection() as conn:
        user = conn.execute(
            "SELECT * FROM accounts WHERE accountno=?",
            (accountno,)
        ).fetchone()

    if user and verify_pin(pin, user["pin_hash"]):
        return user

    return None


def get_account(accountno):

    with get_connection() as conn:
        return conn.execute(
            "SELECT * FROM accounts WHERE accountno=?",
            (accountno,)
        ).fetchone()


# ---------------- TRANSACTION FUNCTIONS ----------------

def deposit_money(accountno, amount):

    with get_connection() as conn:
        conn.execute("""
            UPDATE accounts
            SET balance = balance + ?
            WHERE accountno = ?
        """, (amount, accountno))

        conn.execute("""
            INSERT INTO transactions
            (accountno, transaction_type, amount)
            VALUES (?, 'Deposit', ?)
        """, (accountno, amount))


def withdraw_money(accountno, amount):

    with get_connection() as conn:

        cursor = conn.execute("""
            UPDATE accounts
            SET balance = balance - ?
            WHERE accountno = ?
            AND balance >= ?
        """, (amount, accountno, amount))

        if cursor.rowcount == 0:
            return False

        conn.execute("""
            INSERT INTO transactions
            (accountno, transaction_type, amount)
            VALUES (?, 'Withdrawal', ?)
        """, (accountno, amount))

    return True


def update_account(accountno, name, email, pin=None):

    with get_connection() as conn:

        if pin:
            conn.execute("""
                UPDATE accounts
                SET name=?, email=?, pin_hash=?
                WHERE accountno=?
            """, (name, email, hash_pin(pin), accountno))

        else:
            conn.execute("""
                UPDATE accounts
                SET name=?, email=?
                WHERE accountno=?
            """, (name, email, accountno))


def delete_account(accountno):

    with get_connection() as conn:

        conn.execute(
            "DELETE FROM transactions WHERE accountno=?",
            (accountno,)
        )

        conn.execute(
            "DELETE FROM accounts WHERE accountno=?",
            (accountno,)
        )


def get_transactions(accountno):

    with get_connection() as conn:
        return conn.execute("""
            SELECT transaction_type, amount, timestamp
            FROM transactions
            WHERE accountno=?
            ORDER BY id DESC
        """, (accountno,)).fetchall()


# ---------------- STREAMLIT CONFIGURATION ----------------

st.set_page_config(
    page_title="Maharashtra Bank",
    page_icon="🏦",
    layout="wide"
)

create_database()

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "accountno" not in st.session_state:
    st.session_state.accountno = None


# ---------------- CUSTOM UI ----------------

st.title("🏦 MAHARASHTRA BANK")
st.caption("Your trusted banking management system")

st.divider()

menu = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Create Account",
        "Login",
        "Deposit Money",
        "Withdraw Money",
        "Account Details",
        "Update Details",
        "Transaction History",
        "Delete Account",
        "Logout"
    ]
)


# ---------------- HOME ----------------

if menu == "Home":

    st.subheader("Welcome to Maharashtra Bank!")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info("🏦 Secure Banking")

    with col2:
        st.success("💰 Easy Transactions")

    with col3:
        st.warning("👤 Account Management")

    st.markdown("""
    ### Available Services

    - Create a new bank account.
    - Deposit money into your account.
    - Withdraw money from your account.
    - View your account information.
    - Update your personal information.
    - Check your transaction history.
    - Delete your bank account.
    """)


# ---------------- CREATE ACCOUNT ----------------

elif menu == "Create Account":

    st.subheader("📝 Create New Account")

    with st.form("create_account_form"):

        name = st.text_input("Enter your name")
        age = st.number_input(
            "Enter your age",
            min_value=1,
            max_value=120,
            step=1
        )

        email = st.text_input("Enter your email")

        pin = st.text_input(
            "Create 4-digit PIN",
            type="password",
            max_chars=4
        )

        confirm = st.form_submit_button(
            "Create Account",
            use_container_width=True
        )

        if confirm:

            if not name.strip():
                st.error("Please enter your name.")

            elif age < 18:
                st.error("You must be at least 18 years old.")

            elif not re.fullmatch(
                r"[^@\s]+@[^@\s]+\.[^@\s]+",
                email.strip()
            ):
                st.error("Enter a valid email address.")

            elif not re.fullmatch(r"\d{4}", pin):
                st.error("PIN must contain exactly 4 digits.")

            else:
                accountno = create_account(
                    name.strip(),
                    age,
                    email.strip(),
                    pin
                )

                st.success("Account created successfully!")

                st.info(f"Your Account Number: {accountno}")

                st.warning(
                    "Please save your account number securely."
                )


# ---------------- LOGIN ----------------

elif menu == "Login":

    st.subheader("🔐 Account Login")

    with st.form("login_form"):

        accountno = st.text_input("Account Number")

        pin = st.text_input(
            "Enter your PIN",
            type="password",
            max_chars=4
        )

        submit = st.form_submit_button(
            "Login",
            use_container_width=True
        )

        if submit:

            user = authenticate(accountno.strip(), pin)

            if user:

                st.session_state.logged_in = True
                st.session_state.accountno = accountno.strip()

                st.success("Login successful!")

            else:
                st.error("Invalid account number or PIN.")


# ---------------- LOGIN PROTECTION ----------------

elif menu in [
    "Deposit Money",
    "Withdraw Money",
    "Account Details",
    "Update Details",
    "Transaction History",
    "Delete Account"
]:

    if not st.session_state.logged_in:

        st.warning("Please login first to access this service.")

        st.stop()

    accountno = st.session_state.accountno
    user = get_account(accountno)

    if user is None:

        st.session_state.logged_in = False
        st.session_state.accountno = None

        st.error("Account not found. Please login again.")
        st.stop()


    # ---------------- DEPOSIT ----------------

    if menu == "Deposit Money":

        st.subheader("💰 Deposit Money")

        st.metric("Available Balance", f"₹{user['balance']:,.2f}")

        with st.form("deposit_form"):

            amount = st.number_input(
                "Enter amount to deposit",
                min_value=0.0,
                step=100.0
            )

            submit = st.form_submit_button("Deposit Money")

            if submit:

                if amount <= 0:
                    st.error("Enter an amount greater than zero.")

                else:
                    deposit_money(accountno, amount)

                    st.success(
                        f"₹{amount:,.2f} deposited successfully!"
                    )

                    st.rerun()


    # ---------------- WITHDRAW ----------------

    elif menu == "Withdraw Money":

        st.subheader("💸 Withdraw Money")

        st.metric("Available Balance", f"₹{user['balance']:,.2f}")

        with st.form("withdraw_form"):

            amount = st.number_input(
                "Enter amount to withdraw",
                min_value=0.0,
                step=100.0
            )

            submit = st.form_submit_button("Withdraw Money")

            if submit:

                if amount <= 0:
                    st.error("Enter an amount greater than zero.")

                elif amount > user["balance"]:
                    st.error("Insufficient funds!")

                elif withdraw_money(accountno, amount):

                    st.success(
                        f"₹{amount:,.2f} withdrawn successfully!"
                    )

                    st.rerun()

                else:
                    st.error("Transaction failed. Please try again.")


    # ---------------- ACCOUNT DETAILS ----------------

    elif menu == "Account Details":

        st.subheader("👤 Account Details")

        col1, col2 = st.columns(2)

        with col1:

            st.write("**Account Holder:**", user["name"])

            st.write("**Account Number:**", user["accountno"])

            st.write("**Age:**", user["age"])

        with col2:

            st.write("**Email:**", user["email"])

            st.write("**Account Type:** Savings")

            st.metric(
                "Account Balance",
                f"₹{user['balance']:,.2f}"
            )


    # ---------------- UPDATE DETAILS ----------------

    elif menu == "Update Details":

        st.subheader("✏️ Update Account Details")

        st.info("Age and balance cannot be changed.")

        with st.form("update_form"):

            name = st.text_input(
                "New Name",
                value=user["name"]
            )

            email = st.text_input(
                "New Email",
                value=user["email"]
            )

            pin = st.text_input(
                "New 4-digit PIN (leave blank to skip)",
                type="password",
                max_chars=4
            )

            submit = st.form_submit_button("Update Details")

            if submit:

                if not name.strip():
                    st.error("Name cannot be empty.")

                elif not re.fullmatch(
                    r"[^@\s]+@[^@\s]+\.[^@\s]+",
                    email.strip()
                ):
                    st.error("Enter a valid email.")

                elif pin and not re.fullmatch(r"\d{4}", pin):
                    st.error("PIN must contain exactly 4 digits.")

                else:

                    update_account(
                        accountno,
                        name.strip(),
                        email.strip(),
                        pin if pin else None
                    )

                    st.success("Account updated successfully!")

                    st.rerun()


    # ---------------- TRANSACTION HISTORY ----------------

    elif menu == "Transaction History":

        st.subheader("📜 Transaction History")

        transactions = get_transactions(accountno)

        if transactions:

            st.dataframe(
                [
                    {
                        "Transaction Type": t["transaction_type"],
                        "Amount": f"₹{t['amount']:,.2f}",
                        "Date": t["timestamp"]
                    }
                    for t in transactions
                ],
                use_container_width=True,
                hide_index=True
            )

        else:
            st.info("No transactions found.")


    # ---------------- DELETE ACCOUNT ----------------

    elif menu == "Delete Account":

        st.subheader("🗑️ Delete Bank Account")

        st.warning(
            "Deleting your account will permanently remove "
            "your account and transaction history."
        )

        confirmation = st.checkbox(
            "I understand and want to delete my account."
        )

        if st.button(
            "Delete Account",
            type="primary",
            disabled=not confirmation
        ):

            delete_account(accountno)

            st.session_state.logged_in = False
            st.session_state.accountno = None

            st.success("Account deleted successfully!")

            st.rerun()


# ---------------- LOGOUT ----------------

elif menu == "Logout":

    st.session_state.logged_in = False
    st.session_state.accountno = None

    st.success("You have been logged out successfully.")

    st.rerun()


# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "© 2026 Maharashtra Bank | Banking Management System"
)
