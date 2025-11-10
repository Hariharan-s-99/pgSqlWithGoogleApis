# Gmail Automation System

A Python-based automation system for reading, filtering, and processing Gmail emails using the Gmail API.

## Project Structure

```
project_root/
├── .env                     # Environment variables
├── .gitignore               # Git ignore file
├── credentials.json         # Google API client secrets (local only)
├── token.json               # OAuth token (local only)
├── pyproject.toml           # Project dependencies
├── uv.lock                  # Lock file for dependencies
├── docker-compose.yml       # Docker configuration
├── README.md                # This file
├── .vscode/                 # VS Code settings
│   └── launch.json
│
└── src/
    ├── core/                # Core functionality
    │   ├── __init__.py
    │   ├── db.py            # Database operations
    │   └── enums.py         # Enumerations and constants
    │
    ├── gmail_reader/        # Gmail reading module
    │   ├── __init__.py
    │   ├── main.py          # Entry point for reader
    │   ├── gmail_client.py  # Gmail API client wrapper
    │   └── email_parser.py  # Email parsing utilities
    │
    ├── gmail_filter/        # Gmail filtering module
    │   ├── __init__.py
    │   ├── main.py          # Entry point for filter
    │   └── rules.py         # Filtering rules and logic
    │
    └── utils/               # Shared utilities
        ├── __init__.py
        ├── date_utils.py    # Date/time utilities
        └── email_utils.py   # Email processing utilities
```

## Features

- **Gmail Reader**: Fetch and parse emails from Gmail using the Gmail API and stoes in DB
- **Gmail Filter**: Apply custom filtering rules to organize and process emails and do ations in DB
- **Database Integration**: Store and manage email data
- **Modular Design**: Separate modules for reading, filtering, and utilities

## Prerequisites

- Python 3.8+
- Google Cloud Project with Gmail API enabled
- Gmail API credentials (OAuth 2.0)

## Setup

### 1. Clone the Repository

### 2. Install Dependencies

```bash
uv sync
```

### 3. Configure Google API Credentials

Place your `credentials.json` file (Gmail API OAuth 2.0 credentials) in the project root directory.

### 4. Environment Variables

Create a `.env` file in the project root:

```env
POSTGRES_USER=
POSTGRES_PASSWORD=
POSTGRES_DB=
PGADMIN_DEFAULT_EMAIL=
PGADMIN_DEFAULT_PASSWORD=
DB_PORT=
DB_HOST=
```

### 5. Start Services with Docker

Start the required services (PostgreSQL, etc.) using Docker:

```bash
docker-compose up -d
```

### 6. Run the Application

### Gmail Reader

Fetch and store emails from Gmail. On the first run, the application will open a browser window for OAuth authentication and generate a `token.json` file. If the token doesn't exist or is invalid, a new one will be generated automatically.

```bash
python -m src.gmail_reader.main
```

### Gmail Filter

Apply filtering rules to stored emails:

```bash
python -m src.gmail_filter.main
```

## Development

### VS Code Configuration

The project includes VS Code launch configurations in `.vscode/launch.json` for debugging.

### Project Structure

- **core/**: Contains shared core functionality like database models and enums
- **gmail_reader/**: Handles fetching and parsing emails from Gmail
- **gmail_filter/**: Applies filtering rules to emails
- **utils/**: Shared utility functions for date handling and email processing