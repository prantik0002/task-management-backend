# Task Management Backend

A REST API for managing tasks, built using **FastAPI, PostgreSQL, SQLAlchemy, Docker, and Pytest**.

Task Management Backend provides APIs to create, retrieve, update, and delete tasks. It uses PostgreSQL for persistent data storage, SQLAlchemy for database operations, and Docker Compose to run the application and database in separate containers.

The project also includes automated API testing using Pytest and a GitHub Actions CI workflow that automatically runs tests whenever code is pushed to the `main` branch or a pull request is created.

## Features

- Create new tasks.
- Retrieve all tasks.
- Retrieve individual tasks by ID.
- Update existing tasks.
- Delete tasks.
- Input validation using Pydantic.
- PostgreSQL database integration.
- SQLAlchemy ORM for database operations.
- Docker containerisation.
- Docker Compose for managing application and database services.
- PostgreSQL data persistence using Docker volumes.
- Automated API testing using Pytest.
- Code coverage measurement using pytest-cov.
- Continuous Integration using GitHub Actions.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Programming language |
| FastAPI | Backend REST API framework |
| PostgreSQL | Relational database |
| SQLAlchemy | Object Relational Mapper (ORM) |
| Psycopg | PostgreSQL database driver |
| Pydantic | Request validation |
| Docker | Application containerisation |
| Docker Compose | Multi-container management |
| Pytest | Automated testing |
| HTTPX2 | HTTP client support for API testing |
| pytest-cov | Code coverage measurement |
| GitHub Actions | Continuous Integration |

## Project Structure

```text
task-management-backend/
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── tests/
│   ├── conftest.py
│   └── test_tasks.py
│
├── .coveragerc
├── .dockerignore
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── database.py
├── main.py
├── models.py
├── requirements.txt
└── README.md
```

## API Endpoints

The application provides the following REST API endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/health` | Health check |
| POST | `/tasks` | Create a new task |
| GET | `/tasks` | Retrieve all tasks |
| GET | `/tasks/{task_id}` | Retrieve a task by ID |
| PUT | `/tasks/{task_id}` | Update an existing task |
| DELETE | `/tasks/{task_id}` | Delete a task |

### API Documentation

FastAPI automatically generates interactive API documentation.

Once the application is running, visit:

```text
http://localhost:8000/docs
```

You can use Swagger UI to explore and test all available endpoints.

## Getting Started

### Prerequisites

Make sure you have the following installed:

- Python 3.12 or higher
- Docker Desktop
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/prantik0002/task-management-backend.git
```

Navigate into the project directory:

```bash
cd task-management-backend
```

### 2. Create a Virtual Environment

```bash
python3.12 -m venv .venv
```

Activate the environment on macOS/Linux:

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application Using Docker Compose

Make sure Docker Desktop is running.

Build and start the application:

```bash
docker compose up --build -d
```

This starts two services:

- **API:** FastAPI application running on port `8000`.
- **Database:** PostgreSQL running inside a Docker container.

Docker Compose also configures a health check for PostgreSQL and waits for the database to become healthy before starting the API.

### 5. Access the Application

Open the interactive API documentation:

```text
http://localhost:8000/docs
```

Health check:

```text
http://localhost:8000/health
```

### 6. Stop the Application

```bash
docker compose down
```

This stops and removes the application containers and network while preserving the PostgreSQL data volume.

To remove the database volume as well, Docker Compose supports:

```bash
docker compose down -v
```

**Warning:** This also deletes the persisted PostgreSQL data.

## Database

The application uses PostgreSQL to store task information.

SQLAlchemy is used to interact with the database through ORM models.

### Task Model

| Column | Type | Description |
|---|---|---|
| id | Integer | Primary key |
| title | String(150) | Task title |
| description | Text | Task description |
| completed | Boolean | Task completion status |
| created_at | DateTime | Task creation timestamp |

The PostgreSQL database runs in a Docker container, and a named Docker volume is used to preserve data even when containers are stopped and recreated.

## Automated Testing

The project includes automated API tests using Pytest.

A separate in-memory SQLite database is used during testing to isolate test data from the development PostgreSQL database.

### Run Tests

```bash
python -m pytest -v
```

### Run Tests with Code Coverage

```bash
python -m pytest --cov=main --cov-report=term-missing -v
```

### Test Coverage

The project currently includes **11 automated test cases** covering:

- Root and health endpoints.
- Task creation.
- Retrieving all tasks.
- Retrieving individual tasks.
- Updating tasks.
- Deleting tasks.
- Missing task handling.
- Input validation.
- Nonexistent task handling.

The current test suite achieves **100% statement coverage for `main.py`**.

## Continuous Integration – GitHub Actions

The project uses GitHub Actions to automate testing.

Workflow configuration:

```text
.github/workflows/tests.yml
```

The workflow is triggered automatically when:

- Code is pushed to the `main` branch.
- A pull request targeting the `main` branch is created or updated.

### CI Workflow

The GitHub Actions pipeline performs the following steps:

1. Checks out the repository.
2. Sets up Python 3.12.
3. Installs project dependencies.
4. Configures SQLite for automated testing.
5. Runs the Pytest suite with code coverage reporting.

This helps identify errors before changes are merged into the main branch.

## Author

**Prantik Sarkar**

- GitHub: https://github.com/prantik0002
- LinkedIn: https://www.linkedin.com/in/prantik-sarkar/

## License

No license has been added to this repository yet.