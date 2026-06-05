# Job Application Tracker API

A backend project built with FastAPI that helps users keep track of their job applications throughout the hiring process.

The goal of this project was to practise backend development concepts such as REST API design, database relationships, data validation, and working with PostgreSQL. It was also designed to simulate a realistic application that could be useful for students, graduates, or job seekers managing multiple applications at the same time.

## Features

### Company Management
- Create, view, update, and delete companies.
- Store useful information such as company name, website, industry, and location.

### Job Application Tracking
- Track applications submitted to different companies.
- Store job title, location, application source, status, and job type.
- Update application progress as it moves through different hiring stages.

### Interview Management
- Add multiple interview stages for each application.
- Record interview dates, interview type, and completion status.

### Notes
- Add personal notes and follow-up information to applications.
- Keep all application-related information in one place.

### Filtering and Statistics
- Filter applications based on status, company, or job type.
- View summary statistics to better understand job search progress.

## Tech Stack

- FastAPI
- PostgreSQL
- SQLAlchemy
- Alembic
- Pydantic
- Python Dotenv
- Pydantic Settings

## Database Structure

### Companies
Stores information about employers.

### Job Applications
Stores application details and links each application to a company.

### Interviews
Stores interview records related to a specific application.

### Notes
Stores comments and additional information related to an application.

## API Endpoints

### Companies
- GET /companies
- POST /companies
- GET /companies/{id}
- PUT /companies/{id}
- DELETE /companies/{id}

### Applications
- GET /applications
- POST /applications
- GET /applications/{id}
- PUT /applications/{id}
- DELETE /applications/{id}

### Interviews
- GET /applications/{id}/interviews
- POST /applications/{id}/interviews
- PUT /interviews/{id}
- DELETE /interviews/{id}

### Notes
- GET /applications/{id}/notes
- POST /applications/{id}/notes
- PUT /notes/{id}
- DELETE /notes/{id}

### Statistics
- GET /stats/summary

## Installation

Clone the repository and install the required packages:

bash pip install -r requirements.txt 

Create a .env file using the example provided:

bash cp .env.example .env 

Update the database connection string with your PostgreSQL credentials.

Run the database migrations:

bash alembic upgrade head 

Start the development server:

bash uvicorn app.main:app --reload 

The API documentation will be available at:

text http://127.0.0.1:8000/docs 

## What I Practised

Through this project I focused on:

- Designing RESTful APIs with FastAPI.
- Working with relational databases using PostgreSQL.
- Creating database models and relationships with SQLAlchemy.
- Data validation using Pydantic.
- Managing database migrations with Alembic.
- Structuring a backend project in a maintainable way.
- Building and testing CRUD operations.

## Future Improvements

Some features that could be added in future versions include:

- User authentication and authorization.
- Resume and cover letter uploads.
- Interview reminders.
- Exporting application data to CSV or PDF.
- Docker support for easier deployment.
- Unit and integration testing.
