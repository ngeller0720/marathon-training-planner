# Marathon Training Planner

## Project Overview

[Write a short paragraph explaining your motivation,
the problem your application solves, and its intended users.]

## Application Features

- Interactive runner performance dashboard
- Planned versus actual workout comparisons
- Weekly mileage and completion tracking
- Personalized training plan generation
- Create, update and delete planned workouts
- Log completed workouts
- Individual workout split analysis
- Training journal and recovery tracking

## Technology Stack

- MySQL: Relational database
- Firebase Cloud Firestore: NoSQL database
- Python: Backend and application logic
- Streamlit: Frontend and user interface
- Plotly: Dynamic data visualizations
- Pandas: Data processing
- GitHub: Version control

## Installation and Dependencies

The application requires Python, MySQL Server,
and a Firebase project with Cloud Firestore enabled.

Install the required Python packages:

```bash
python3 -m pip install -r requirements.txt
```

## MySQL Setup

Open MySQL Workbench and execute the following
SQL files in order:

1. Phase_4_Schema.sql
2. Phase_4_inserts.sql
3. Phase_4_views.sql

Create a MySQL user for the application:

```sql
create user 'marathon_app'@'localhost'
identified by 'your_password';

grant select, insert, update, delete
on marathon_training.*
to 'marathon_app'@'localhost';
```

Replace your_password with a password of your choice.

The application connects to the marathon_training
database on localhost using port 3306.

## Firestore Setup

1. Create a Firebase project.
2. Enable Cloud Firestore.
3. Navigate to Project Settings.
4. Select Service Accounts.
5. Generate a new private key.
6. Save the downloaded key in the main project folder
   as firebase_credentials.json.

The credentials file is excluded from GitHub
for security purposes.

The Firestore database contains two collections:

- workout_splits
- training_journal

Import the sample documents using:

```bash
python3 import_firestore.py
```

## Firestore Index Configuration

Navigate to Firestore Database, select Indexes,
and create the following composite index:

| Property | Value |
|---|---|
| Collection ID | training_journal |
| First field | runner_id (Ascending) |
| Second field | journal_date (Descending) |
| Query scope | Collection |

Wait until the index is enabled before running
the application.

[Explain why this index supports retrieving
the three most recent journal entries for a runner.]

## Running the Application

From the main project directory, run:

```bash
python3 -m streamlit run app.py
```

Open the local URL provided in the terminal.

Enter the MySQL password created during setup
and select a runner from the sidebar.

## Index Diagnostics

Run the following command to evaluate
the Firestore composite index:

```bash
python3 index_diagnostics.py
```

The diagnostic script displays the index used,
execution statistics, index entries scanned,
documents scanned and documents returned.

## Project Files

| File | Purpose |
|---|---|
| app.py | Main performance dashboard |
| database.py | SQL and NoSQL database operations |
| training_generator.py | Training plan generation logic |
| index_diagnostics.py | Firestore Query Explain diagnostics |
| export_firestore.py | Exports Firestore documents |
| import_firestore.py | Imports Firestore seed data |
| firestore_seed.json | NoSQL sample data |
| Phase_4_Schema.sql | Relational database schema |
| Phase_4_inserts.sql | Relational sample data |
| Phase_4_views.sql | SQL views and aggregations |
| requirements.txt | Python dependencies |
| pages/ | Additional Streamlit application pages |
| .gitignore | Excludes credentials and local files |