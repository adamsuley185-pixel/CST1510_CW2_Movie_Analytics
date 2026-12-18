Movie Analytics Dashboard

CST1510 Coursework 2 — A Python Streamlit application for exploring and analysing movie data.

About

Movie Analytics Dashboard is a Python-based web application developed for CST1510 Coursework 2. It allows users to register, log in securely, upload movie datasets and explore movie information through data previews, statistics and visualisations.

The application uses the IMDb Top 1000 movies dataset ("imdb_top_1000.csv"), containing 1,000 movie records and 16 columns.

Features

- User Authentication – User registration and login.
- Password Security – Password hashing using bcrypt.
- SQLite Database – Stores application user information.
- CSV Upload – Allows users to upload movie datasets.
- Dataset Preview – Displays uploaded movie information.
- Data Visualisation – Generates charts using selected numerical columns.
- Dataset Information – Displays information about records, columns and missing values.
- Protected Dashboard – Provides dashboard access to authenticated users.

Tech Stack

Area| Technology
Programming language| Python
Web application| Streamlit
Data processing| Pandas
Database| SQLite
Password security| bcrypt
Dataset| IMDb Top 1000 CSV

Getting Started

Prerequisites

- Python 3.11 or later
- Visual Studio Code
- Git (optional, for cloning the repository)

Installation

1. Clone or download the project repository.
2. Open the project folder in Visual Studio Code.
3. Create and activate a Python virtual environment.

Windows:

python -m venv .venv
.venv\Scripts\activate

4. Install the required libraries:

pip install streamlit pandas bcrypt

Running the Application

Run the Movie Analytics Dashboard using:

streamlit run dashboard.py

The application will open in your web browser.

Usage

1. Open the application.
2. Register a new user account.
3. Log in using your registered credentials.
4. Upload the IMDb Top 1000 CSV dataset.
5. Explore the dataset preview and information.
6. Select numerical columns to view data visualisations.
7. Log out when finished.

Project Structure

CST1510_CW2/
│
├── .venv/              # Python virtual environment
├── app.py              # Main Streamlit application
├── dashboard.py        # Movie analytics dashboard
├── movies.db           # SQLite database
├── .gitignore          # Git exclusion rules
└── README.md           # Project documentation

Database and Security

- SQLite is used for persistent application data storage.
- bcrypt is used to hash passwords before storage.
- User authentication protects access to the dashboard.
- Database operations use parameterised SQL queries where implemented.
- The virtual environment should not be uploaded to GitHub.

Testing

The application should be tested using the following scenarios:

1. Register a new user account.
2. Attempt to register an existing username.
3. Log in using valid credentials.
4. Attempt login using an incorrect password.
5. Access the dashboard after successful login.
6. Upload a valid CSV dataset.
7. Upload an invalid or unsupported file.
8. Select different numerical columns and check the visualisations.

Record the actual results of these tests before submission.

Deployment

The application can optionally be deployed using Streamlit Community Cloud.

Deployment instructions and the live application link will be added if deployment is completed.

Author

Name: [ADAM SULEIMAN MSANGI]
Student ID: [M01129144]
Programme: BSc Artificial Intelligence and Data Science
Module: CST1510
University: Middlesex University Mauritius

Acknowledgements

- Dataset: IMDb Top 1000 Movies dataset.
- Libraries: Python, Streamlit, Pandas and bcrypt.
- Development assistance: ChatGPT was used for learning, debugging guidance and documentation assistance.