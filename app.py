import json
import os
import random
import string

import streamlit as st

DB_FILE = "data.json"

st.set_page_config(page_title="Bank", page_icon="🏦", layout="centered")

st.markdown(
    """
    <style>
    .block-container { max-width: 720px; padding-top: 2.5rem; }
    h1, h2, h3 { letter-spacing: -0.01em; }
    div[data-testid="stMetric"] {
        background: rgba(128,128,128,0.08);
        border-radius: 10px;
        padding: 14px 18px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------- data layer ----------
def load_data():
    if not os.path.exists(DB_FILE):
        return []
    try:
        with open(DB_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return []


def save_data(data):
    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=2)


def acc_no(user):
    # supports older records saved with a lowercase key
    return user.get("accountNo.") or user.get("accountno.")


def generate_account_no(existing):
    while True:
        chars = (
            random.choices(string.digits, k=3)
            + random.choices(string.ascii_letters, k=2)
            + random.choices("!@#$%^&*()-+", k=1)
        )
        random.shuffle(chars)
        number = "".join(chars)
        if number not in existing:
            return number


def authenticate(data, account_no, pin):
    """Return the matching user dict, or None."""
    if not account_no or not pin.strip().isdigit():
        return None
    for user in data:
        if acc_no(user) == account_no.strip() and user.get("pin") == int(pin):
            return user
    return None


def login_fields(key):
    c1, c2 = st.columns(2)
    account_no = c1.text_input("Account number", key=f"{key}_acc")
    pin = c2.text_input("PIN", type="password", max_chars=4, key=f"{key}_pin")
    return account_no, pin


def bad_login():
    st.error("Account number or PIN is incorrect.")


# ---------- pages ----------
def create_account():
    st.subheader("Create account")
    with st.form("create_form", clear_on_submit=False):
        name = st.text_input("Full name")
        c1, c2 = st.columns(2)
        age = c1.number_input("Age", min_value=0, max_value=120, value=18, step=1)
        phone = c2.text_input("Phone number")
        email = st.text_input("Email")
        pin = st.text_input("Choose a 4-digit PIN", type="password", max_chars=4)
        submitted = st.form_submit_button("Create account", type="primary")

    if not submitted:
        return

    if not name.strip():
        st.error("Enter your name.")
    elif age < 18:
        st.error("You must be 18 or older to open an account.")
    elif not phone.strip().isdigit():
        st.error("Phone number should contain digits only.")
    elif "@" not in email:
        st.error("Enter a valid email address.")
    elif not (pin.isdigit() and len(pin) == 4):
        st.error("PIN must be exactly 4 digits.")
    else:
        data = load_data()
        number = generate_account_no([acc_no(u) for u in data])
        data.append(
            {
                "name": name.strip(),
                "age": int(age),
                "phone": int(phone),
                "email": email.strip(),
                "pin": int(pin),
                "accountNo.": number,
                "balance": 0,
            }
        )
        save_data(data)
        st.success("Account created. Save your account number — you need it to sign in.")
        st.code(number, language=None)


def deposit():
    st.subheader("Deposit money")
    account_no, pin = login_fields("dep")
    amount = st.number_input(
        "Amount (max 10,000 per deposit)", min_value=0, max_value=10000, step=100
    )
    if st.button("Deposit", type="primary"):
        data = load_data()
        user = authenticate(data, account_no, pin)
        if not user:
            bad_login()
        elif amount <= 0:
            st.error("Enter an amount greater than 0.")
        else:
            user["balance"] += int(amount)
            save_data(data)
            st.success(f"Deposited {amount:,}. New balance: {user['balance']:,}")


def withdraw():
    st.subheader("Withdraw money")
    account_no, pin = login_fields("wd")
    amount = st.number_input("Amount", min_value=0, step=100)
    if st.button("Withdraw", type="primary"):
        data = load_data()
        user = authenticate(data, account_no, pin)
        if not user:
            bad_login()
        elif amount <= 0:
            st.error("Enter an amount greater than 0.")
        elif user["balance"] < amount:
            st.error(f"Insufficient balance. You have {user['balance']:,}.")
        else:
            user["balance"] -= int(amount)
            save_data(data)
            st.success(f"Withdrew {amount:,}. New balance: {user['balance']:,}")


def show_details():
    st.subheader("Account details")
    account_no, pin = login_fields("show")
    if st.button("Show details", type="primary"):
        user = authenticate(load_data(), account_no, pin)
        if not user:
            bad_login()
            return
        st.metric("Balance", f"{user['balance']:,}")
        st.write(f"**Name:** {user['name']}")
        st.write(f"**Age:** {user['age']}")
        st.write(f"**Phone:** {user.get('phone', user.get('contact', ''))}")
        st.write(f"**Email:** {user['email']}")
        st.write(f"**Account number:** `{acc_no(user)}`")


def update_details():
    st.subheader("Update details")
    st.caption("Leave a field empty to keep it as is. Account number and balance can't be changed.")
    account_no, pin = login_fields("upd")
    name = st.text_input("New name")
    c1, c2 = st.columns(2)
    age = c1.text_input("New age")
    phone = c2.text_input("New phone number")
    email = st.text_input("New email")
    new_pin = st.text_input("New PIN (4 digits)", type="password", max_chars=4)

    if st.button("Save changes", type="primary"):
        data = load_data()
        user = authenticate(data, account_no, pin)
        if not user:
            bad_login()
            return

        errors = []
        if age and not (age.isdigit() and int(age) >= 18):
            errors.append("Age must be a number, 18 or older.")
        if phone and not phone.isdigit():
            errors.append("Phone number should contain digits only.")
        if email and "@" not in email:
            errors.append("Enter a valid email address.")
        if new_pin and not (new_pin.isdigit() and len(new_pin) == 4):
            errors.append("PIN must be exactly 4 digits.")
        if errors:
            for e in errors:
                st.error(e)
            return

        if name.strip():
            user["name"] = name.strip()
        if age:
            user["age"] = int(age)
        if phone:
            user["phone"] = int(phone)
            user.pop("contact", None)
        if email:
            user["email"] = email.strip()
        if new_pin:
            user["pin"] = int(new_pin)

        save_data(data)
        st.success("Your details have been updated.")


def delete_account():
    st.subheader("Delete account")
    st.warning("This permanently removes your account and balance.")
    account_no, pin = login_fields("del")
    confirm = st.checkbox("I understand this can't be undone")
    if st.button("Delete account", type="primary", disabled=not confirm):
        data = load_data()
        user = authenticate(data, account_no, pin)
        if not user:
            bad_login()
        else:
            data.remove(user)
            save_data(data)
            st.success("Your account has been deleted.")


# ---------- layout ----------
PAGES = {
    "Create account": create_account,
    "Deposit": deposit,
    "Withdraw": withdraw,
    "Account details": show_details,
    "Update details": update_details,
    "Delete account": delete_account,
}

st.title("🏦 Bank")
choice = st.sidebar.radio("What would you like to do?", list(PAGES))
PAGES[choice]()