# Trade Opportunities API

## Overview

This project is a FastAPI-based backend service that analyzes Indian market sectors and generates structured trade opportunity reports.

The API is designed with a modular architecture and includes authentication, rate limiting, and structured responses suitable for real-world backend systems.

---

## Features

* Sector-based market analysis (`/analyze/{sector}`)
* JWT-based authentication
* Rate limiting to prevent abuse
* Input validation and error handling
* Structured markdown-style responses
* Modular code architecture

---

## Tech Stack

* Python
* FastAPI
* Uvicorn
* JWT (Authentication)
* SlowAPI (Rate limiting)

---

## Project Structure

trade-opportunities-api/
│── core/          # Security and rate limiting
│── routes/        # API endpoints
│── services/      # Business logic
│── utils/         # Helper functions
│── main.py        # Application entry point

---

## API Endpoints

### 1. Login

**GET /login**

Generates a JWT token for authentication.

---

### 2. Analyze Sector

**GET /analyze/{sector}**

Returns a structured market analysis report for the given sector.

Example:

```
/analyze/pharmaceuticals
```

---

## Sample Response

```
{
  "sector": "pharmaceuticals",
  "report": "Market analysis report...",
  "meta": {
    "cached": false,
    "user": "demo_user"
  }
}
```

---

## Setup Instructions

1. Clone the repository

```
git clone <your-repo-link>
cd trade-opportunities-api
```

2. Create virtual environment

```
python -m venv venv
venv\Scripts\activate
```

3. Install dependencies

```
pip install -r requirements.txt
```

4. Run the server

```
uvicorn main:app --reload
```

5. Open in browser

```
http://127.0.0.1:8000/docs
```

---

## Authentication Flow

1. Call `/login` to get token
2. Click "Authorize" in Swagger UI
3. Enter:

```
Bearer <your_token>
```

4. Access protected endpoints

---

## Design Decisions

* Used FastAPI for high performance and built-in validation
* Implemented JWT authentication for secure access
* Added rate limiting to prevent excessive usage
* Used in-memory storage for simplicity as per requirements
* Structured code into layers for maintainability

---

## Future Improvements

* Integration with real-time financial data APIs
* Database support for persistent storage
* Advanced AI-based analysis
* Frontend dashboard for visualization

---

## Author

PRASAD MAJJI

---

## Summary

This project demonstrates backend development skills including API design, authentication, rate limiting, and structured data handling.
