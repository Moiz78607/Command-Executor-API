# Linux Command Executor API

A FastAPI project that executes predefined Linux system commands and returns their output in JSON format.

## Features

- Health Check Endpoint
- System Uptime Information
- Disk Usage Information
- Memory Usage Information
- Current User Information
- Proper Error Handling
- Secure Command Execution

## Technologies Used

- Python
- FastAPI
- Uvicorn
- Linux Commands
- subprocess
- Git & GitHub

---

## Project Structure

```text
linux-command-executor/
│
├── main.py
├── requirements.txt
│
├── routes/
│   └── system.py
│
└── utils/
    └── command_executor.py
```

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
```

### Move Into Project

```bash
cd linux-command-executor
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Server

```bash
uvicorn main:app --reload
```

Server:

```text
http://127.0.0.1:8000
```

Swagger Docs:

```text
http://127.0.0.1:8000/docs
```

---

## API Endpoints

### Health Check

```http
GET /health
```

Response:

```json
{
  "status": "healthy"
}
```

---

### System Uptime

```http
GET /system/uptime
```

---

### Disk Usage

```http
GET /system/disk
```

---

### Memory Usage

```http
GET /system/memory
```

---

### Current User

```http
GET /system/user
```

---

## Security Note

This API only executes predefined commands:

- uptime
- df -h
- free -m
- whoami

Custom command execution is intentionally disabled for security reasons.

---

## Author

Moiz