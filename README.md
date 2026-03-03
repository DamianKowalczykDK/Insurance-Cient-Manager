# 🚀 Insurance Client Manager: Automated ETL & Billing Pipeline

[![Python](https://img.shields.io/badge/Python-3.13-blue.svg)](https://www.python.org/)  
[![Type Checking](https://img.shields.io/badge/Mypy-Strict-informational.svg)](http://mypy-lang.org/)
[![Linter](https://img.shields.io/badge/Linter-Ruff-orange.svg)](https://docs.astral.sh/ruff/)
[![Test Coverage](https://img.shields.io/badge/Coverage-100%25-brightgreen.svg)](https://damiankowalczykdk.github.io/insurance-client-manager/docs/index.html)  
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

## 📖 Overview

**Insurance Client Manager** is a robust Python-based automation pipeline designed to process insurance client data, manage financial schedules, and automate billing. 

Instead of relying on manual data entry, this system acts as an **ETL (Extract, Transform, Load) engine** that seamlessly parses legacy Excel data stores, validates business logic, and integrates with the **Fakturownia REST API** for automated invoice generation. The background scheduler ensures zero-touch monthly reporting and client notifications.

### 🎯 Key Business Capabilities:
* **Automated Data Ingestion:** Safely reads and processes client data from Excel (`Clients.xlsx`) using memory-efficient techniques.
* **Billing Automation:** Auto-generates and dispatches invoices via Fakturownia API.
* **Asynchronous Notifications:** SMTP-based email reminders for upcoming and overdue payments.
* **Scheduled Operations:** Background workers handle daily cleanups, state updates, and dynamic Excel report generation.

---

## 🏗️ Architecture & Data Flow

The application follows a modular, service-oriented architecture, ensuring clear separation of concerns between data extraction, business logic, and external integrations.

```mermaid
graph TD
    A[Excel Data Store] -->|Extract / Pandas| B(ClientService)
    B -->|Transform & Validate| C{Core Business Logic}
    C -->|Generate Invoice| D[InvoiceService]
    C -->|Notify Client| E[EmailService]
    D -->|REST API| F((Fakturownia API))
    E -->|SMTP| G((Email Provider))
    H[APScheduler Worker] -->|Triggers Daily| C
    C -->|Load / Generate| I[Monthly Excel Reports]
```

---

## ✨ Technical Highlights & Best Practices

### ⚡ Performance & Data Processing
* **Memory Optimization:** Implemented efficient data parsing techniques to handle large datasets without memory bloating.
* **Dynamic Styling:** Programmatic generation of styled Excel reports (`CellStyle`) for clear business readability (highlighting overdue states).

### 🛡️ Code Quality & Reliability
* **Zero-Bug Policy:** Achieved **100% test coverage** using `pytest` for both unit and integration tests.
* **Static Typing:** Strict type checking enforced by `mypy` to prevent runtime type errors.
* **Modern Tooling:** Utilizing `Poetry` for deterministic dependency management and `Ruff` for ultra-fast linting and formatting.

### ⚙️ Background Processing
* **APScheduler Integration:** Non-blocking background jobs (`main_scheduler.py`) manage the lifecycle of client subscriptions autonomously.

---

## 💻 Tech Stack

* **Language:** Python 3.13
* **Data Processing:** `openpyxl`, `pandas`
* **Integrations:** `httpx` (Fakturownia API), `smtplib`
* **Infrastructure & Quality:** `Poetry`, `pytest`, `mypy`, `ruff`, `.env` (python-dotenv)

---

## 🚀 Getting Started

### 1. Clone Repository
```bash
git clone [https://github.com/DamianKowalczykDK/insurance-client-manager.git](https://github.com/DamianKowalczykDK/insurance-client-manager.git)
cd insurance-client-manager
```

### 2. Environment Configuration
Securely configure your API keys and SMTP credentials:
```bash
cp .env.example .env
# Edit .env with your Fakturownia API token and Email credentials
```

### 3. Setup Dependencies (Poetry)
```bash
poetry install
poetry shell
```

### 4. Quality Checks (Linting & Testing)
Ensure code integrity before running:
```bash
# Run strict type checking
poetry run mypy src/

# Run fast linting
poetry run ruff check .

# Run tests with coverage
poetry run pytest --cov=src --cov-report=term-missing
```

---

## 📝 Usage & Operations

The system exposes a clean programmatic API via `ClientService`.

### Adding a Client & Validating State
```python
from datetime import date
from src.model.client import Client
from src.service.client_service import client_service

new_client = Client(
    name="John Doe",
    email="john@example.com",
    insurance_company="ACME Insurance",
    car_model="Toyota Corolla",
    car_year=2020,
    price=1500.00,
    next_payment=date(2026, 7, 10)
)

client_service.add_client(new_client)
```

### 🕒 Running the Autonomous Worker
To start the background scheduler that handles daily billing and notifications:
```bash
poetry run python main_scheduler.py
```

*Expected Output:*
```text
INFO:apscheduler.scheduler: Scheduler started successfully.
INFO:root: [WORKER] Monitoring active client subscriptions...
INFO:httpx: HTTP Request: POST [https://example.fakturownia.pl/invoices.json](https://example.fakturownia.pl/invoices.json) "HTTP/1.1 201 Created"
INFO:root: [SUCCESS] Invoice generated and reminder sent to john@example.com
```

---

## 📂 Project Structure

```text
insurance-client-manager/
├── src/
│   ├── excel/          # ETL extractors and loaders
│   ├── scheduler/      # Background worker configurations
│   ├── model/          # Pydantic/Dataclass domain models
│   ├── service/        # Core business logic and external APIs
│   └── config.py       # Environment variable validation
├── tests/              # Pytest suite
├── main.py             # CLI / Entry point
├── main_scheduler.py   # Daemon entry point
├── pyproject.toml      # Poetry & Linter configurations
└── .env.example        # Secrets template
```

---
*Designed and engineered by [Damian Kowalczyk](https://github.com/DamianKowalczykDK).
Focus on automation, type safety, and clean architecture.*
