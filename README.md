# AI Ticket Triage Service

A FastAPI backend service that uses an LLM to analyze support tickets and return validated structured JSON output.

## Goal

This project demonstrates how to use an LLM in a backend application where the output must be predictable, structured, and safe for frontend consumption.

Instead of returning free-form text, the service asks the AI model to classify and triage a support ticket, then validates the result with Pydantic before returning it.

## Tech Stack

- Python
- FastAPI
- Pydantic
- Groq API
- OpenAI-compatible SDK
- Environment variables
- Logging
- Uvicorn

## Features

- REST API with FastAPI
- `POST /ask` endpoint for simple AI answers
- `POST /tickets/triage` endpoint for structured ticket triage
- Request validation with Pydantic
- AI-generated structured JSON output
- JSON parsing with `json.loads`
- Response validation with Pydantic
- Error handling for invalid AI JSON
- Error handling for invalid AI response structure
- Provider timeout
- Logging and response time logging
- Swagger documentation

## Project Structure

```text
ai-ticket-triage-service/
│
├── app/
│   ├── routes/
│   │   ├── ask_routes.py
│   │   └── ticket_routes.py
│   │
│   ├── ask_service.py
│   ├── ticket_service.py
│   ├── llm_service.py
│   ├── schemas.py
│   ├── config.py
│   ├── logger.py
│   └── main.py
│
├── .env
├── requirements.txt
└── README.md
```

## Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_BASE_URL=https://api.groq.com/openai/v1
GROQ_MODEL=llama-3.1-8b-instant
APP_NAME=AI Ticket Triage Service
```

## Run the Project

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the server:

```bash
uvicorn app.main:app --reload
```

Open Swagger UI:

```text
http://127.0.0.1:8000/docs
```

## Health Check

```http
GET /health
```

Response:

```json
{
  "status": "ok"
}
```

## Config Check

```http
GET /config-check
```

Response example:

```json
{
  "app_name": "AI Ticket Triage Service",
  "has_groq_api_key": true,
  "groq_base_url": "https://api.groq.com/openai/v1",
  "groq_model": "llama-3.1-8b-instant"
}
```

## Simple Ask Endpoint

```http
POST /ask
```

Request:

```json
{
  "question": "What is FastAPI?"
}
```

Response:

```json
{
  "answer": "FastAPI is a modern Python web framework for building APIs."
}
```

## Ticket Triage Endpoint

```http
POST /tickets/triage
```

Request:

```json
{
  "message": "The app crashes when I click download PDF after generating a report.",
  "product_area": "Reports",
  "user_type": "CUSTOMER",
  "urgency_hint": "User is blocked before a demo"
}
```

Response example:

```json
{
  "category": "BUG",
  "priority": "CRITICAL",
  "summary": "App crashes when clicking download PDF after report generation",
  "probable_cause": "Exception during PDF generation or download handling, possibly due to memory limits or missing dependencies",
  "suggested_team": "Backend",
  "required_information": [
    "Stack trace or error logs from the crash",
    "Environment details",
    "Steps to reproduce the crash"
  ],
  "suggested_next_steps": [
    "Request the user to provide the crash logs",
    "Reproduce the issue in a staging environment",
    "Check server logs for exceptions during PDF generation"
  ],
  "customer_reply": "Thank you for reporting this. We are looking into the crash and need a few details to help us resolve it quickly."
}
```

## Request Schema

```json
{
  "message": "string",
  "product_area": "string",
  "user_type": "CUSTOMER | INTERNAL_USER | DEVELOPER | MANAGER",
  "urgency_hint": "string or null"
}
```

## Response Schema

```json
{
  "category": "BUG | FEATURE_REQUEST | QUESTION | INCIDENT | TASK | OTHER",
  "priority": "LOW | MEDIUM | HIGH | CRITICAL",
  "summary": "string",
  "probable_cause": "string",
  "suggested_team": "Frontend | Backend | DevOps | QA | Product | Support | Unknown",
  "required_information": ["string"],
  "suggested_next_steps": ["string"],
  "customer_reply": "string"
}
```

## How Structured AI Output Works

The ticket triage flow is:

```text
User ticket
→ FastAPI request validation
→ Prompt generation
→ Groq API call
→ Raw AI response as text
→ json.loads()
→ Pydantic response validation
→ Safe JSON response
```

The important idea is that the LLM output is never trusted directly.

Even if the model returns something that looks like JSON, the backend still parses and validates it before returning it to the client.

## Error Handling

The service handles:

- Missing API key
- AI provider failures
- Empty AI responses
- Invalid JSON returned by the AI
- Valid JSON with invalid structure
- Invalid request input

## Example Use Cases

This pattern can be reused for:

- Support ticket triage
- Bug report classification
- Incident prioritization
- Customer support assistants
- Internal helpdesk tools
- AI-powered admin dashboards

## What I Learned

- How to make an LLM return structured JSON
- How to separate prompt logic from route logic
- How to parse AI output safely
- How to validate AI output with Pydantic
- Why AI output should not be trusted blindly
- How to design AI responses that are safe for frontend use

## Status

Project completed as part of an AI engineering learning roadmap.

Current version includes:

- Basic AI text endpoint
- Structured AI ticket triage endpoint
- Validated JSON output
- Clean service separation
- Error handling for unreliable AI responses