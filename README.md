
# Voyante

Voyante is a web application for travel agency management, developed as part of a university software development project at the University of Belgrade.

The application provides an employee-facing interface for managing travel agency data, creating and maintaining travel arrangements, and reviewing customer reservations.

The system is built using Python, Flask, SQLAlchemy, and MariaDB.

## Project Status

The main employee-facing functionalities have been implemented. The project is currently in its final testing and documentation stage.

## Technologies

- Python
- Flask
- Flask-SQLAlchemy
- SQLAlchemy
- MariaDB
- PyMySQL
- HTML
- CSS
- JavaScript
- Jinja2
- Git and GitHub

## Implemented Features

### Database and Application Setup

- Designed and implemented a relational database structure consisting of 19 tables.
- Created SQLAlchemy models and defined relationships between database entities.
- Established a connection between the Flask application and the MariaDB database.
- Organized the application into separate client, employee, and authentication blueprints.
- Implemented database initialization and seed commands for populating demonstration data.

### Employee Authentication

- Implemented employee login and logout functionality.
- Added session-based access control for employee routes.
- Restricted access to employee management pages to authenticated employees.
- Implemented password hashing for employee authentication.

### Employee Dashboard

- Implemented a dashboard connected to database records.
- Displayed the total number of reservations.
- Displayed the number of newly created reservations.
- Displayed the number of currently active travel arrangements.
- Added navigation links to the main employee management sections.

### Catalog Management

Implemented the creation and display (CREATE and READ) of catalog records for:

- Tourist destinations
- Accommodations
- Accommodation units
- Transport providers
- Transport services
- Excursions

### Travel Arrangement Management

Implemented all four CRUD operations for travel arrangements:

- **CREATE** – Creating new travel arrangements.
- **READ** – Displaying existing arrangements and their details.
- **UPDATE** – Editing arrangement information and associated services.
- **DELETE** – Removing arrangements while handling their related records.

Additional functionality:

- Linking arrangements with accommodation units, transport services, and excursions.
- Selecting accommodation units based on the chosen accommodation.
- Searching and filtering accommodation units, transport services, and excursions when creating or editing arrangements.
- Validating required fields, prices, dates, and selected database records.
- Preventing duplicate travel arrangements based on selected identifying information.
- Preventing the deletion of arrangements that have existing reservations.

### Reservation Overview

- Implemented the READ functionality for customer reservations.
- Displayed reservation details, associated travel arrangements, passenger information, passenger counts, and reservation statuses.
- Added search functionality for filtering reservations.
- Populated the database with fictional reservation records using seed commands.

Reservation creation, modification, and cancellation workflows are outside the scope of the currently implemented application.

## Database Structure

The database consists of 19 relational tables covering:

- Employees and customers
- Tourist destinations and business partners
- Accommodations and accommodation units
- Transport providers and transport services
- Tourist guides and excursions
- Travel arrangements and their associated services
- Reservations and passengers

Foreign keys and relationship tables are used to maintain connections between related entities.

## Installation and Setup

### Prerequisites

- Python 3
- MariaDB or MySQL
- XAMPP or another local MariaDB/MySQL environment
- Git

### 1. Clone the repository

```bash
git clone https://github.com/ognjenkorosec/voyante.git
cd voyante
```

### 2. Create and activate a virtual environment

The following commands are intended for Windows Command Prompt:

```bash
py -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure the database

Start the MariaDB/MySQL service.

Create a database named:

```sql
CREATE DATABASE voyante_db;
```

Check the database connection settings in `config.py`.

The relevant database settings are:

```python
SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:@localhost/voyante_db"
SQLALCHEMY_TRACK_MODIFICATIONS = False
```

Update the username or password if your local database configuration is different.

### 5. Initialize database tables

Run:

```bash
python -m flask --app app init-db
```

### 6. Populate the database with seed data

Run the following commands in the specified order:

```bash
python -m flask --app app seed-prevoznik
python -m flask --app app seed-zaposleni
python -m flask --app app seed-izlet-tip
python -m flask --app app seed-status
python -m flask --app app seed-mesta
python -m flask --app app seed-partneri
python -m flask --app app seed-smestaji
python -m flask --app app seed-jedinice
python -m flask --app app seed-prevoznici
python -m flask --app app seed-vodici
python -m flask --app app seed-prevoz
python -m flask --app app seed-izleti
python -m flask --app app seed-aranzmani
python -m flask --app app seed-aranzman-jedinice
python -m flask --app app seed-aranzman-prevoz
python -m flask --app app seed-aranzman-izleti
python -m flask --app app seed-klijenti
python -m flask --app app seed-rezervacije
```

These commands populate the database with the initial data required for application testing and demonstration.

### 7. Set employee passwords

After populating the database, run:

```bash
python pass.py
```

The script will prompt you to enter and confirm an initial password for all seeded employees with email addresses.

The password must contain at least 12 characters.

### 8. Run the application

```bash
python -m flask --app app run --debug
```

Open the local address displayed in the terminal in your web browser.

## Project Scope and Limitations

The main focus of the project is the employee-facing travel agency management interface.

The implemented functionality covers catalog management, travel arrangement management, employee authentication, and reservation overview.

Reservation records are populated through seed data and displayed in a read-only employee interface.

Reservation creation, modification, and cancellation workflows are not implemented.

The application is developed as an academic project and is intended for local development, testing, and demonstration rather than production deployment.

## Test Data Notice

All data used in this project is fictional and intended exclusively for development, testing, and demonstration purposes.

Names, JMBG numbers, email addresses, phone numbers, companies, accommodations, transport providers, and travel arrangements are synthetic and do not represent real persons or businesses.

Serbian personal identification number (JMBG) values are intentionally invalid placeholders and must not be interpreted or used as real personal identification numbers.

All prices, dates, routes, and travel arrangements are illustrative and do not represent actual commercial offers.

## Use of AI Tools

AI tools were used as development assistance during the project, particularly for repetitive SQLAlchemy model-definition work based on the designed Entity-Relationship model, code review, debugging, and suggestions for improving application functionality.

AI-generated suggestions were reviewed, adapted, and tested during development. The project author is responsible for the final implementation and understanding of the application's functionality and code.
