<div align="center">

# Earthquake Data App

**An application designed to assist researchers in managing, analysing and visualising earthquake data from around the whorld.**
[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/built%20with-Streamlit-ff4b4b.svg)](https://streamlit.io/)

<video controls src="Earthquake Data App.mp4" title="Title"></video>

![Dashboard_top](image-3-1.png)


</div>

## About

This application helps researchers and students manage and analyse earthquake data from around the world. It provides tools for visualising seismic activity and maintaining earthquake records. The data used by the appliction is sourced from the United States Geological Survey (USGS) earthquake database. 

## Features

- **Secure login** – registration and sign-in with bcrypt-hashed passwords
- **SQLite database** – full CRUD using parameterised queries
- **Data page** – filters, metrics and charts built with Streamlit
- **AI chat page** – AI-powered assistant for analizing and summarising earthquake records
- **External data** – fetched and loaded automatically from the USGS Earthquake API

## Tech Stack

| Area       | Tools                    |
|------------|--------------------------|
| Language   | Python 3.11              |
| Web app    | Streamlit                |
| Database   | SQLite                   |
| Security   | bcrypt, Streamlit secrets|
| Data       | pandas, requests         |
| Data source| USGS Earthquake API      |
| AI         | Groq API (GPT-OSS 120B)  |


## Getting Started

**Prerequisites:** Python 3.11+ and Git.

```bash
git clone https://github.com/Anna-Facchin/CST1510-02.git
cd CST1510-02
python -m venv .venv
.venv\Script\activate    
pip install -r requirements.txt
python fetch_data.py               # download the data
python load_data.py                # load it into the database
streamlit run main.py
```

### Configuration

This application requires a Groq API key to use the AI Chat feature.
Store the key in `.streamlit/secrets.toml`. **Never commit this file.**

```toml
AI_API_KEY = "your-key-here"
```

## Usage

1. **Register** a new account and **log in**.
2. Open the **Data** page to explore the data.
3. View the ** Dashboard** page to analyse earthquake trends using charts, filters and summary statistics.
4. Use the **Manage** page to add, edit or delete records.
5. Open the **Chat AI** page to ask questions about the earthquake data using AI assistant.

[![Login](image-4.png)](CST1510-02\image-4.png)
[![Ask AI](image-5.png)](C:\Users\graci\Documentos\MDX\CST1510-02\image-5.png)

```text
## Project Structure
CST1510-02/
├── main.py                    # Streamlit entry point
├── pages/
│   ├── 1_Data.py              # Explore and filter earthquake data
│   ├── 2_Dashboard.py         # Charts, metrics and visualisations
│   ├── 3_Manage.py            # Add, edit and delete records
│   └── 4_Ask_AI.py            # AI-powered chat assistant
├── app_model/
│   ├── __init__.py            # Identifies a folder as a Python package
│   ├── db.py                  # Database connection functions
│   ├── users.py               # User registration and authentication
|   ├── schema.py              # Define the creation of the user's table
│   ├── records.py             # Earthquake record operations
│   ├── session.py             # Session and login management
│   └── ai.py                  # AI integration functions
├── DATA/
│   └── raw.csv                # Earthquake dataset
├── fetch_data.py              # Download earthquake data from USGS
├── load_data.py               # Load data into SQLite
├── tests/                     # Test files
├── .streamlit/
│   └── secrets.toml           # API keys (excluded from GitHub)
├── requirements.txt
├── .gitignore
└── README.md
```

## Security

- Passwords are hashed and salted with **bcrypt**; plain-text passwords are never stored.
- All SQL uses **parameterised queries** to prevent SQL injection.
- API keys are stored in `.streamlit/secrets.toml`, which is listed in `.gitignore`.
- Protected pages check `st.session_state` and redirect logged-out users to the login page.


## Author

**Anna Gracielle Facchin dos Santos** · Student ID - M01140508 · [GitHub](https://github.com/Anna-Facchin)
Built for **CST1510**, Middlesex University.

## Acknowledgements

- **Data:** United States Geological Survey (USGS) Earthquake Catalog – https://earthquake.usgs.gov/fdsnws/event/1/query
- **Libraries:** requests, Streamlit, bcrypt, pandas, sqlite3, and Groq.
- **Generative AI:** Groq API using GPT-OSS 120B model to answer questions about earthquake data.
