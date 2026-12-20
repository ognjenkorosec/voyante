# Voyante

Voyante is a web application for travel agency management, developed as part of a university software development project at the University of Belgrade.

The application is primarily intended for travel agency employees. It provides tools for managing catalog data, creating and maintaining travel arrangements, and reviewing customer reservations.

The application is built with Python, Flask, SQLAlchemy, MariaDB, HTML, CSS, JavaScript, and Jinja2.

## Implemented functionality

### Employee authentication

- Employee login and logout.
- Session-based access control for employee management pages.
- Password hashing for employee accounts.

### Employee dashboard

- Total number of recorded reservations.
- Number of newly created reservations.
- Number of travel arrangements currently within their sales period.
- Navigation to the main employee management sections.

### Catalog management

Employees can add and view the following catalog records:

- Tourist destinations.
- Accommodations and accommodation units.
- Transport providers and transport services.
- Excursions.
- Tourist guides.

Catalog records are not all fully editable or deletable. The catalog functionality is limited to the operations implemented in the application.

### Travel arrangement management

All four CRUD operations are implemented for travel arrangements:

- **Create:** create a travel arrangement and associate accommodation units, transport services, and excursions with it.
- **Read:** view the travel arrangement list and its associated information.
- **Update:** edit arrangements that do not have existing reservations, including their associated services.
- **Delete:** delete arrangements that do not have existing reservations.

Additional functionality includes:

- Selecting accommodation units that belong to the chosen accommodation.
- Searching and filtering available accommodation units, transport services, and excursions in arrangement forms.
- Validating required fields, positive prices, date order, and selected database records.
- Checking for duplicate arrangements during creation using the arrangement name, accommodation, and travel dates.
- Preventing changes to, and deletion of, arrangements that have existing reservations.

### Reservation overview

- Read-only overview of customer reservations.
- Display of the associated travel arrangement, passenger information, passenger count, and reservation status.
- Search functionality for reservations.
- Fictional reservation records are inserted using the seed commands.

Reservation creation, modification, and cancellation are outside the scope of the implemented application.

## Database

The relational database contains 19 tables covering:

- Employees and customers.
- Tourist destinations and business partners.
- Accommodations and accommodation units.
- Transport providers and transport services.
- Tourist guides and excursions.
- Travel arrangements and their associated services.
- Reservations and passengers.

SQLAlchemy models define the database tables, foreign keys, and relationships between related records.

## Technologies

- Python
- Flask
- Flask-SQLAlchemy / SQLAlchemy
- MariaDB (or MySQL)
- PyMySQL
- python-dotenv
- HTML, CSS, JavaScript, and Jinja2
- Git and GitHub

## Installation and setup

The commands below are intended for Windows Command Prompt. Run them from the project folder unless stated otherwise.

### Prerequisites

- Python 3 installed and available from the terminal.
- Git.
- MariaDB or MySQL. XAMPP can be used to run the local database service.

### 1. Clone the repository

```bash
git clone https://github.com/ognjenkorosec/voyante.git
cd voyante
```

### 2. Create and activate a virtual environment

```bash
py -m venv venv
venv\Scripts\activate
```

If you are using PowerShell instead of Command Prompt, activate the environment with:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Create the local environment file

The application reads its Flask `SECRET_KEY` from a local `.env` file. This file must be created in the project root, in the same folder as `app.py` and `config.py`.

Generate a random key by running:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Create a file named `.env` and add the generated value in this format:

```env
SECRET_KEY=paste_the_generated_value_here
```

Replace the example value with the generated key. Do not add quotation marks around it. Keep the `.env` file local: it is listed in `.gitignore` and must not be committed or uploaded to GitHub.

### 5. Configure and create the database

Start the MariaDB/MySQL service in XAMPP or in your chosen database environment.

Create a database named `voyante_db`:

```sql
CREATE DATABASE voyante_db;
```

The current default connection string in `config.py` is:

```python
SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:@localhost/voyante_db"
```

This default uses the `root` database user with an empty password and a database server running on `localhost`. If your local database uses a different host, username, port, or password, update the connection string in `config.py` to match your environment.

### 6. Create the database tables

With the virtual environment activated, run:

```bash
python -m flask --app app init-db
```

This command creates the tables defined by the SQLAlchemy models. It does not delete existing data or migrate changes to existing tables. For a fresh installation, use a new empty `voyante_db` database.

### 7. Populate the database with demonstration data

Run the seed commands in the following order:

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

The commands insert the initial records required for the demonstration. Run them after the tables have been created. The seed functions check for existing records before inserting many of the initial records, but the recommended setup is to use a new, empty database and follow the listed order.

### 8. Set the employee passwords

After seeding the database, run:

```bash
python pass.py
```

The script asks you to enter and confirm one initial password. That password is hashed and assigned to all employee records that have an email address. It must contain at least 12 characters.

The seeded employee email addresses are:

- `marko@voyante.rs`
- `ana@voyante.rs`
- `petar@voyante.rs`

Use the password you set with `pass.py` when signing in with one of these accounts.

### 9. Run the application

```bash
python -m flask --app app run
```

Open the local address shown in the terminal. By default, Flask serves the application at `http://127.0.0.1:5000/`.

The employee login page is available at:

```text
http://127.0.0.1:5000/auth/login
```

The root page (`/`) is the client-facing landing page. The employee management interface is accessed after signing in.

## Project scope and limitations

The main focus of Voyante is the employee-facing travel agency management interface.

The implemented scope includes employee authentication, dashboard statistics, catalog entry and review, travel arrangement CRUD, and read-only reservation review.

Reservation records are populated using demonstration data and displayed to employees. Reservation creation, modification, and cancellation workflows are not implemented. Catalog records are not all subject to full CRUD; the four CRUD operations are provided for travel arrangements.

The application is an academic project intended for local development, testing, and demonstration. It is not presented as a production-ready system.

## Testing

Manual functional test cases and their recorded results are documented in [`Testing.md`](Testing.md). The documented tests cover the main employee-facing workflows, validation, arrangement updates and deletion, and search functionality.

For a fresh setup, use the installation steps above before repeating the tests.

## Demonstration data notice

All data included in the seed files is fictional and is intended exclusively for development, testing, and demonstration.

Names, JMBG values, email addresses, phone numbers, companies, accommodations, transport providers, and travel arrangements are synthetic. JMBG values are intentionally invalid placeholders and must not be interpreted or used as real personal identification numbers. Prices, dates, routes, and arrangements are illustrative and do not represent actual commercial offers.

## Use of AI tools

AI tools were used as development assistance for selected project activities, including SQLAlchemy model-definition work based on the designed Entity-Relationship model, code review, debugging, and suggestions for application improvements. AI-generated suggestions were reviewed and adapted during development. A separate AI statement describes the use of AI across the project areas.

The project author is responsible for the final implementation and for understanding the submitted application code.