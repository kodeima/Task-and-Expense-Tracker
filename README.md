# Task Logger and Expense Tracker

A Python and Flask expense tracking application that records expenses with automatic timestamps, logs user activities, stores data in CSV files, and uses Pandas to generate spending summaries.

## Project Overview
The Task Logger & Expense Tracker is a small web-based application built with Python and Flask.

Users can:
- View recorded expenses
- Add new expenses
- Categorize expenses
- Automatically record the date and time an expense was added
- View spending summaries
- Track activities performed within the application

The project also uses Pandas to analyze the expense data ad calculate useful statistics such as total spending, average expense, highest expense, and number of expenses.

---

## Features

### Expense Management

- Add expenses with a description, category, and amount
- Automatically generate a timestamp when an expense is added
- Store expenses in expense.csv
- Display recorded expenses in a table

### Activity Logging

The application records user activities such as:

- Viewing expenses
- Adding an expense
- Viewing the summary

Activities are stored in `activity_log.csv` with their corresponding timestamps.

### Expense Analysis

Pandas is used to analyze the stored expense data and calculate:

- Total amount spent
- Average expense
- Highest expense
- Number of expenses

### Web Interface

The Flask application provides separate pages for:

- Viewing expenses
- Adding expenses
- Viewing the expense summary

Flash messages are also used to provide feedback after actions such as successfully adding an expense.

---

## How to Run

1. Clone the repository

    `git clone <your-repository-url>`

2. Navigate into the project

    `cd task_expense_tracker`

3. Create a virtual environment

    `python -m venv venv`

4. Activate the virtual environment

    On Windows:
        `venv\cripts\activate`

5. Install the required packages

    `pip install -r requirements.txt`

The project requires Flask and Pandas

- Start the Flask aplication with:

`python app.py`

Flask will provide a local address in the terminal, normally:

`http://127.0.0.1:5000/`

Open the address in your browser.