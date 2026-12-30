
import streamlit as st
import sqlite3
import hashlib
import secrets
import re
from contextlib import contextmanager


# =====================================================
#                  DATABASE CONFIGURATION
# =====================================================

DB_NAME = "bank.db"


@contextmanager
def get_connection():
    conn = sqlite3.connect(DB_NAME, timeout=10)
    conn.row_factory = sqlite3.Row

    try:
        yield conn
        conn.commit()

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()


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
                    CHECK(balance >= 0)
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                accountno TEXT NOT NULL,
                transaction_type TEXT NOT NULL,
                amount REAL NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY(accountno)
                    REFERENCES accounts(accountno)
            )
        """)

        conn.execute("PRAGMA foreign_keys = ON")


# =====================================================
#                     PIN SECURITY
# =====================================================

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


# =====================================================
#                   ACCOUNT FUNCTIONS
# =====================================================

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


# =====================================================
#                  TRANSACTION FUNCTIONS
# =====================================================

def deposit_money(accountno, amount):

    with get_connection() as conn:

        cursor = conn.execute("""
            UPDATE accounts
            SET balance = balance + ?
            WHERE accountno = ?
        """, (amount, accountno))

        if cursor.rowcount == 0:
            return False

        conn.execute("""
            INSERT INTO transactions
            (accountno, transaction_type, amount)
            VALUES (?, 'Deposit', ?)
        """, (accountno, amount))

    return True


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
            """, (
                name,
                email,
                hash_pin(pin),
                accountno
            ))

        else:

            conn.execute("""
                UPDATE accounts
                SET name=?, email=?
                WHERE accountno=?
            """, (
                name,
                email,
                accountno
            ))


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


# =====================================================
#                   VALIDATION FUNCTIONS
# =====================================================

def valid_email(email):

    return bool(
        re.fullmatch(
            r"[^@\s]+@[^@\s]+\.[^@\s]+",
            email.strip()
        )
    )


def valid_pin(pin):

    return bool(re.fullmatch(r"\d{4}", pin))


# =====================================================
#                  STREAMLIT CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Maharashtra Bank",
    page_icon="🏦",
    layout="wide"
)

create_database()


# =====================================================
#                    SESSION STATE
# =====================================================

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "accountno" not in st.session_state:
    st.session_state.accountno = None


# =====================================================
#                     CUSTOM CSS
# =====================================================

st.markdown("""
<style>

.main {
    background-color: #f5f7fa;
}

.stButton > button {
    border-radius: 8px;
    font-weight: bold;
}

div[data-testid="stMetric"] {
    background-color: #eaf1ff;
    padding: 15px;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
#                       HEADER
# =====================================================

st.title("🏦 MAHARASHTRA BANK")

st.caption("Your Trusted Banking Management System")

st.divider()


# =====================================================
#                      SIDEBAR
# =====================================================

menu = st.sidebar.radio(
    "BANKING SERVICES",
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

if st.session_state.logged_in:

    st.sidebar.success("Account Logged In")

    st.sidebar.write(
        f"Account: {st.session_state.accountno}"
    )

else:

    st.sidebar.info("Please login to access your account.")


# =====================================================
#                         HOME
# =====================================================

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
    ### Our Banking Services

    - Create a new bank account.
    - Deposit money.
    - Withdraw money.
    - View account details.
    - Update personal information.
    - View transaction history.
    - Delete your bank account.

    ### Get Started

    Select a service from the sidebar to continue.
    """)


# =====================================================
#                    CREATE ACCOUNT
# =====================================================

elif menu == "Create Account":

    st.subheader("📝 Create New Account")

    with st.form("create_account_form"):

        name = st.text_input("Enter Your Name")

        age = st.number_input(
            "Enter Your Age",
            min_value=1,
            max_value=120,
            step=1
        )

        email = st.text_input("Enter Your Email")

        pin = st.text_input(
            "Create 4-Digit PIN",
            type="password",
            max_chars=4
        )

        submit = st.form_submit_button(
            "Create Account",
            use_container_width=True
        )

        if submit:

            if not name.strip():

                st.error("Please enter your name.")

            elif age < 18:

                st.error("You must be at least 18 years old.")

            elif not valid_email(email):

                st.error("Please enter a valid email address.")

            elif not valid_pin(pin):

                st.error("PIN must contain exactly 4 digits.")

            else:

                try:

                    accountno = create_account(
                        name.strip(),
                        age,
                        email.strip(),
                        pin
                    )

                    st.success("Account Created Successfully!")

                    st.info(
                        f"Your Account Number: {accountno}"
                    )

                    st.warning(
                        "Please save your account number securely."
                    )

                except sqlite3.Error:

                    st.error("Unable to create account. Please try again.")


# =====================================================
#                         LOGIN
# =====================================================

elif menu == "Login":

    st.subheader("🔐 Account Login")

    with st.form("login_form"):

        accountno = st.text_input("Enter Account Number")

        pin = st.text_input(
            "Enter Your PIN",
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

                st.success("Login Successful!")

                st.rerun()

            else:

                st.error("Invalid Account Number or PIN.")


# =====================================================
#                   LOGIN PROTECTION
# =====================================================

protected_pages = [
    "Deposit Money",
    "Withdraw Money",
    "Account Details",
    "Update Details",
    "Transaction History",
    "Delete Account"
]


if menu in protected_pages:

    if not st.session_state.logged_in:

        st.warning("Please login first.")

        st.stop()

    accountno = st.session_state.accountno

    user = get_account(accountno)

    if user is None:

        st.session_state.logged_in = False

        st.session_state.accountno = None

        st.error("Account not found. Please login again.")

        st.stop()


    # =================================================
    #                    DEPOSIT MONEY
    # =================================================

    if menu == "Deposit Money":

        st.subheader("💰 Deposit Money")

        st.metric(
            "Available Balance",
            f"₹{user['balance']:,.2f}"
        )

        with st.form("deposit_form"):

            amount = st.number_input(
                "Enter Amount to Deposit",
                min_value=0.0,
                step=100.0
            )

            submit = st.form_submit_button("Deposit Money")

            if submit:

                if amount <= 0:

                    st.error("Enter an amount greater than zero.")

                elif deposit_money(accountno, amount):

                    st.success(
                        f"₹{amount:,.2f} Deposited Successfully!"
                    )

                    st.rerun()

                else:

                    st.error("Deposit failed.")


    # =================================================
    #                   WITHDRAW MONEY
    # =================================================

    elif menu == "Withdraw Money":

        st.subheader("💸 Withdraw Money")

        st.metric(
            "Available Balance",
            f"₹{user['balance']:,.2f}"
        )

        with st.form("withdraw_form"):

            amount = st.number_input(
                "Enter Amount to Withdraw",
                min_value=0.0,
                step=100.0
            )

            submit = st.form_submit_button("Withdraw Money")

            if submit:

                if amount <= 0:

                    st.error("Enter an amount greater than zero.")

                elif amount > user["balance"]:

                    st.error("Insufficient Funds!")

                elif withdraw_money(accountno, amount):

                    st.success(
                        f"₹{amount:,.2f} Withdrawn Successfully!"
                    )

                    st.rerun()

                else:

                    st.error("Withdrawal failed. Please try again.")


    # =================================================
    #                    ACCOUNT DETAILS
    # =================================================

    elif menu == "Account Details":

        st.subheader("👤 Account Details")

        col1, col2 = st.columns(2)

        with col1:

            st.write("**Account Holder:**", user["name"])

            st.write("**Account Number:**", user["accountno"])

            st.write("**Age:**", user["age"])

        with col2:

            st.write("**Email:**", user["email"])

            st.write("**Account Type:**", "Savings")

            st.metric(
                "Account Balance",
                f"₹{user['balance']:,.2f}"
            )


    # =================================================
    #                    UPDATE DETAILS
    # =================================================

    elif menu == "Update Details":

        st.subheader("✏️ Update Account Details")

        st.info("Age, Account Number and Balance cannot be changed.")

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
                "New 4-Digit PIN (Leave Blank to Skip)",
                type="password",
                max_chars=4
            )

            submit = st.form_submit_button("Update Details")

            if submit:

                if not name.strip():

                    st.error("Name cannot be empty.")

                elif not valid_email(email):

                    st.error("Please enter a valid email.")

                elif pin and not valid_pin(pin):

                    st.error("PIN must contain exactly 4 digits.")

                else:

                    update_account(
                        accountno,
                        name.strip(),
                        email.strip(),
                        pin if pin else None
                    )

                    st.success("Account Details Updated Successfully!")

                    st.rerun()


    # =================================================
    #                 TRANSACTION HISTORY
    # =================================================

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

            st.info("No Transactions Found.")


    # =================================================
    #                    DELETE ACCOUNT
    # =================================================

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

            st.success("Account Deleted Successfully!")

            st.rerun()


# =====================================================
#                         LOGOUT
# =====================================================

elif menu == "Logout":

    if st.session_state.logged_in:

        st.session_state.logged_in = False

        st.session_state.accountno = None

        st.success("Logged Out Successfully!")

        st.rerun()

    else:

        st.info("You are already logged out.")


# =====================================================
#                         FOOTER
# =====================================================

st.divider()

st.caption(
    "© 2026 Maharashtra Bank | Banking Management System"
)
