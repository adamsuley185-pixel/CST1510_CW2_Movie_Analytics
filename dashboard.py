import streamlit as st
import pandas as pd
import sqlite3
import bcrypt

# =====================================
# 1. APPLICATION CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Movie Analytics Dashboard",
    page_icon="🎬",
    layout="wide"
)

# =====================================
# 2. DATABASE CLASS
# =====================================

class MovieDatabase:

    def __init__(self):
        self.conn = sqlite3.connect(
            "movies.db",
            check_same_thread=False
        )
        self.create_tables()

    def create_tables(self):
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash BLOB NOT NULL
            )
        """)
        self.conn.commit()

    def register_user(self, username, password):
        hashed = bcrypt.hashpw(
            password.encode("utf-8"),
            bcrypt.gensalt()
        )

        try:
            self.conn.execute(
                "INSERT INTO users (username, password_hash) VALUES (?, ?)",
                (username, hashed)
            )
            self.conn.commit()
            return True

        except sqlite3.IntegrityError:
            return False

    def login_user(self, username, password):
        cursor = self.conn.execute(
            "SELECT password_hash FROM users WHERE username = ?",
            (username,)
        )

        result = cursor.fetchone()

        if result:
            return bcrypt.checkpw(
                password.encode("utf-8"),
                result[0]
            )

        return False


# =====================================
# 3. INITIALISE APPLICATION
# =====================================

db = MovieDatabase()

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""


# =====================================
# 4. SIDEBAR NAVIGATION
# =====================================

st.sidebar.title("🎬 Movie Analytics")
st.sidebar.caption("CST1510 Coursework 2")

# =====================================
# 5. REGISTRATION AND LOGIN
# =====================================

if not st.session_state.logged_in:

    page = st.sidebar.radio(
        "Navigation",
        ["Login", "Register"]
    )

    if page == "Register":

        st.title("Create an Account")
        st.write("Register to access the movie dashboard.")

        username = st.text_input("Username")
        password = st.text_input(
            "Password",
            type="password"
        )

        if st.button("Register"):

            if username.strip() and password:

                if db.register_user(username.strip(), password):
                    st.success("Account created successfully!")
                else:
                    st.error("Username already exists.")

            else:
                st.warning("Please complete all fields.")

    elif page == "Login":

        st.title("Welcome Back")
        st.write("Login to access your dashboard.")

        username = st.text_input("Username")
        password = st.text_input(
            "Password",
            type="password"
        )

        if st.button("Login"):

            if db.login_user(username.strip(), password):
                st.session_state.logged_in = True
                st.session_state.username = username.strip()
                st.rerun()

            else:
                st.error("Invalid username or password.")


# =====================================
# 6. PROTECTED MOVIE DASHBOARD
# =====================================

else:

    st.sidebar.success(
        f"Logged in as {st.session_state.username}"
    )

    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.username = ""
        st.rerun()

    st.title("🎬 Movie Analytics Dashboard")

    st.write(
        "Explore movie information and analyse your dataset."
    )

    # Upload movie dataset

    uploaded_file = st.file_uploader(
        "Upload your movie CSV dataset",
        type=["csv"]
    )

    if uploaded_file is not None:

        try:
            df = pd.read_csv(uploaded_file)

            st.subheader("Dataset Preview")

            st.dataframe(
                df,
                use_container_width=True
            )

            # Dataset metrics

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Total Movies", len(df))

            with col2:
                st.metric("Total Columns", len(df.columns))

            # Missing values

            st.subheader("Dataset Information")

            st.write("Missing values:")
            st.dataframe(df.isnull().sum())

            # Visualisation

            numeric_columns = df.select_dtypes(
                include="number"
            ).columns.tolist()

            if numeric_columns:

                selected_column = st.selectbox(
                    "Select a numerical column",
                    numeric_columns
                )

                st.subheader("Data Visualisation")

                st.bar_chart(
                    df[selected_column].dropna()
                )

            else:
                st.warning(
                    "No numerical columns available for visualisation."
                )

        except Exception as error:
            st.error(f"Unable to process dataset: {error}")

    else:
        st.info(
            "Upload your movie CSV file to begin analysis."
        )

       