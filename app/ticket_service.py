import json

from pydantic import ValidationError

from app.llm_service import ask_groq_for_json
from app.logger import logger
from app.schemas import TriageTicketRequest, TriageTicketResponse


def build_ticket_triage_prompt(request: TriageTicketRequest) -> str:
    urgency_hint = request.urgency_hint or "No urgency hint provided."

    return f"""
You are an AI assistant helping a software support team triage incoming tickets.

Analyze the ticket and return ONLY valid JSON.
Do not include markdown.
Do not include explanations outside the JSON.

The JSON must match this exact structure:

{{
  "category": "BUG | FEATURE_REQUEST | QUESTION | INCIDENT | TASK | OTHER",
  "priority": "LOW | MEDIUM | HIGH | CRITICAL",
  "summary": "short summary of the issue",
  "probable_cause": "probable technical or product cause",
  "suggested_team": "Frontend | Backend | DevOps | QA | Product | Support | Unknown",
  "required_information": ["missing information needed to investigate"],
  "suggested_next_steps": ["practical next actions for the team"],
  "customer_reply": "short professional reply to the user"
}}

Rules:
- category must be one of: BUG, FEATURE_REQUEST, QUESTION, INCIDENT, TASK, OTHER
- priority must be one of: LOW, MEDIUM, HIGH, CRITICAL
- suggested_team must be one of: Frontend, Backend, DevOps, QA, Product, Support, Unknown
- required_information must be an array of strings
- suggested_next_steps must be an array of strings
- customer_reply must be helpful and not too long
- If you are not sure, use "Unknown" for suggested_team
- Do not invent logs, IDs, or facts not provided by the user

Ticket:
message: {request.message}
product_area: {request.product_area}
user_type: {request.user_type}
urgency_hint: {urgency_hint}
""".strip()


def triage_ticket_with_ai(request: TriageTicketRequest) -> TriageTicketResponse:
    prompt = build_ticket_triage_prompt(request)

    logger.debug("Generated ticket triage prompt:\n%s", prompt)

    raw_response = ask_groq_for_json(prompt)

    logger.info("Raw Groq ticket triage response:\n%s", raw_response)

    try:
        parsed_response = json.loads(raw_response)
    except json.JSONDecodeError:
        logger.exception("Groq returned invalid JSON")
        raise RuntimeError("AI returned invalid JSON")

    try:
        return TriageTicketResponse.model_validate(parsed_response)
    except ValidationError:
        logger.exception("Groq JSON did not match TriageTicketResponse schema")
        raise RuntimeError("AI returned JSON with invalid structure")
