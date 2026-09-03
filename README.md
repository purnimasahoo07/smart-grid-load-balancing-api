# Smart Grid Load Balancing API

A REST API for smart grid monitoring and load balancing built using **FastAPI**.

## 🚀 Features

* Smart Grid API built with FastAPI
* Receive smart meter readings
* Data validation using Pydantic
* Interactive API documentation using Swagger UI
* REST API endpoints for smart grid monitoring

## 🛠️ Technologies Used

* Python
* FastAPI
* Uvicorn
* Pydantic

## 📂 Project Structure

```text
Smart-Grid-Load-Balancing/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   └── models.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/purnimasahoo07/smart-grid-load-balancing-api.git
```

Go to the project directory:

```bash
cd smart-grid-load-balancing-api
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment:

### Windows PowerShell

```bash
venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## ▶️ Run the Project

Run the following command:

```bash
python -m uvicorn app.main:app --reload
```

The API will run at:

```text
http://127.0.0.1:8000
```

## 📚 API Documentation

After running the project, open:

```text
http://127.0.0.1:8000/docs
```

Swagger UI can be used to test the API endpoints.

## 🔗 API Endpoints

### GET /

Checks whether the Smart Grid API is running.

### POST /meter/readings

Receives smart meter readings.

Example request:

```json
{
  "meter_id": "METER-001",
  "voltage": 230.5,
  "current": 10.2,
  "timestamp": "2026-09-03T21:00:00"
}
```

## 👩‍💻 Author

**Purnima Sahoo**

GitHub: https://github.com/purnimasahoo07
