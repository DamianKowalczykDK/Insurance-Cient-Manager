# 🚀 Insurance Client Manager

[![Python](https://img.shields.io/badge/Python-3.13-blue.svg)](https://www.python.org/)  
[![Excel](https://img.shields.io/badge/Excel-Backend-green.svg)](https://www.microsoft.com/en-us/microsoft-365/excel)  
[![Test Coverage](https://img.shields.io/badge/Coverage-100%25-brightgreen.svg)](https://damiankowalczykdk.github.io/insurance-client-manager/docs/index.html)  
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

## 📖 Overview

Insurance Client Manager is a Python system for managing insurance clients, payments, and invoices.  
It leverages **Excel as a backend** for client data and integrates with **Fakturownia API** for invoices.  
The system supports automated notifications, monthly reporting, and styled Excel tables for readability.

Key functionalities:

* Manage clients in Excel (`Clients.xlsx`)  
* Track upcoming and overdue payments  
* Generate and send invoices via Fakturownia API  
* Email reminders for clients  
* Monthly reports per insurance company  
* Automated background scheduler for notifications & cleanup  
* 100% test coverage  

---

## 🏗️ Architecture & Data Flow

* Client data is stored in an Excel workbook with **main table** and **summary tables**  
* Scheduler monitors payments and triggers **email reminders**  
* Invoice generation communicates with **Fakturownia API**  
* Email service uses SMTP credentials from `.env`  
* Excel tables are **styled** with configurable `CellStyle` for headers, rows, and overdue payments  

---

## ✨ Technical Highlights

### 🗂️ Excel Backend
* Main client table with columns: `NAME, EMAIL, INSURANCE_COMPANY, CAR_MODEL, CAR_YEAR, PRICE, NEXT_PAYMENT`  
* Company summary and metrics tables updated automatically  
* Overdue payments highlighted in red  

### 🔧 Services
* **ClientService:** manages client CRUD, reminders, and reports  
* **EmailService:** sends notifications  
* **InvoiceService:** handles Fakturownia integration  

### 📅 Scheduler
* Automates reminders and cleanup  
* Runs in the background (`main_scheduler.py`)  

### 🧪 Testing
* `pytest` for unit and integration tests  
* HTML coverage report available  
* Deterministic and repeatable tests  

---

## 💻 Tech Stack

### **Backend**
* Python 3.13  
* openpyxl (Excel management)  
* SMTP for email notifications  
* Fakturownia API integration  

### **Infrastructure**
* `.env` configuration for credentials  
* Poetry for dependency management  
* Optional: background scheduler  

---

## 🚀 Getting Started

### 1. Clone repository
```bash
git clone https://github.com/DamianKowalczykDK/insurance-client-manager.git
```
```bash
cd insurance-client-manager
```
### 2. Environment Configuration
* **Copy .env.example to .env and adjust values:** 

```bash
cp .env.example .env
```
### 3. Poetry
* **Install dependencies and activate virtual environment:**

```Bash
poetry install
poetry shell
```
---
## 📝 Client Operations (Executed in `main.py`)
* **In `main.py`, you can perform all core client operations using the `client_service`. These include adding clients, confirming payments, sending reminders, removing overdue clients, generating reports**

### 1. Add a Client

```python
client_service.add_client(Client(
    name="John Doe",
    email="john@example.com",
    insurance_company="ACME Insurance",
    car_model="Toyota Corolla",
    car_year=2020,
    price=1500,
    next_payment=date(2026, 7, 10)
))
```
* logs
```text
Email sent successfully
Email with reminder send to johndoe@example.com
```
* You can add multiple clients by creating more Client objects.

### 2. Confirm a Payment

```python
# Confirm that a client has made their payment
client_service.confirm_payment("johndoe@example.com")
```

### 3. Upcoming Payment Notifications

```python
# Send reminders to clients whose payment is due in the next 3 days
client_service.notify_payment_due_in_days(days_ahead=3)
```
---
## 🕒 Automated Daily Reminders & Cleanup

* To automatically send payment reminders and remove overdue clients every day, use the `main_scheduler.py` script.

```bash
poetry run python main_scheduler.py
```
### ✅ Scheduler Startup Log
* When the scheduler starts successfully, you should see:
```text
INFO:apscheduler.scheduler:Adding job tentatively -- it will be properly scheduled when the scheduler starts
INFO:apscheduler.scheduler:Added job "job_notify_and_cleanup" to job store "default"
INFO:apscheduler.scheduler:Scheduler started
[SCHEDULER] starting ...
```
### 📧 Payment Reminder & Invoice Creation
If a client has an upcoming payment, the system:
* Creates an invoice
* Sends a reminder email
* Logs the action

Example log:
```text
INFO:root:[START] Job started at 2026-03-01T18:19:11.591161
INFO:httpx:HTTP Request: POST https://example.fakturownia.pl/invoices.json "HTTP/1.1 201 Created"
Email sent successfully
Email with reminder send to johndoe@example.com date: 2026-03-02
```
### ❌ Overdue Client Removal
If a client exceeds the allowed overdue period, they are automatically removed from the system.

Example log:
```text
INFO:root:[START] Job started at 2026-03-01T18:25:41.603016
INFO:root:[DONE] Remove overdue clients ['johndoe@example.com']
INFO:apscheduler.executors.default:Job "job_notify_and_cleanup (trigger: interval[0:00:30], next run at: 2026-03-01 18:26:11 CET)" executed successfully
```
---
## 📂 Project Structure
```text
insurance-client-manager/
├── docs/
├── tests/
├── src/
│   ├── excel/
│   │   └── manager/
│   │       ├── base_manager.py
│   │       └── client_manager.py
│   ├── scheduler/
│   │   └── client_scheduler.py
│   ├── model/
│   │   ├── client.py
│   │   ├── report.py
│   │   └── invoice.py
│   ├── service/
│   │   ├── client_service.py
│   │   ├── email_service.py
│   │   └── invoice_service.py
│   └── config.py
├── main.py
├── main_scheduler.py
├── config.py
├── .env
├── pyproject.toml
└── README.md
```
---
## 🤝 Contact

* Designed and implemented by Damian Kowalczyk.
Feel free to connect or explore other backend projects.