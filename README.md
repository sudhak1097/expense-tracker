# Expense Tracker

A responsive Expense Tracker web application developed using Python and Django. It helps users record, manage, filter, and analyse their expenses.

## Features

- Add and edit expenses
- Categorise expenses
- View total and monthly expenses
- Filter expenses by date range
- Visualise spending using pie and bar charts
- Export filtered expense records to CSV
- Responsive dashboard for desktop, tablet, and mobile screens
- Form validation

## Technologies Used

- Python
- Django
- SQLite
- HTML
- CSS
- Bootstrap
- JavaScript
- Chart.js

## Project Structure

```text
expense_tracker/
├── config/
├── tracker/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── tests.py
├── templates/
│   └── tracker/
├── static/
│   ├── CSS/
│   └── JS/
├── manage.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/sudhak1097/expense-tracker.git
cd expense-tracker
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root and add:

```env
DJANGO_SECRET_KEY=your_secret_key
```

Generate your own Django secret key. Do not upload the `.env` file to GitHub.

### 6. Apply database migrations

```bash
python manage.py migrate
```

### 7. Start the development server

```bash
python manage.py runserver
```

Open the application at:

http://127.0.0.1:8000/

## Testing

Run the automated Django tests using:

```bash
python manage.py test tracker
```

## Screenshots

## Screenshots

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Add Expense
![Add Expense](screenshots/add-expense.png)

### Date Filter
![Date Filter](screenshots/date-filter.png)

### CSV Export
![CSV Export](screenshots/csv-export.png)

### Mobile Responsive Dashboard
![Mobile Dashboard](screenshots/mobile-dashboard.png)

## Author

**Sudha K**

GitHub: https://github.com/sudhak1097
## Live Demo

The Expense Tracker application is deployed on Render.

Live Application: https://expense-tracker-w6on.onrender.com