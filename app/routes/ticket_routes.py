import time

from fastapi import APIRouter, HTTPException

from app.logger import logger
from app.schemas import TriageTicketRequest, TriageTicketResponse
from app.ticket_service import triage_ticket_with_ai

router = APIRouter(
    prefix="/tickets",
    tags=["Tickets"],
)


@router.post("/triage", response_model=TriageTicketResponse)
def triage_ticket(request: TriageTicketRequest) -> TriageTicketResponse:
    start_time = time.perf_counter()

    try:
        logger.info("Received /tickets/triage request")

        response = triage_ticket_with_ai(request)

        duration_ms = round((time.perf_counter() - start_time) * 1000, 2)

        logger.info("Successfully triaged ticket in %s ms", duration_ms)

        return response

    except RuntimeError as error:
        duration_ms = round((time.perf_counter() - start_time) * 1000, 2)

        logger.error(
            "Ticket triage validation failed after %s ms: %s",
            duration_ms,
            str(error),
        )

        raise HTTPException(
            status_code=502,
            detail=str(error),
        )

    except ValueError as error:
        duration_ms = round((time.perf_counter() - start_time) * 1000, 2)

        logger.error(
            "Ticket triage configuration error after %s ms: %s",
            duration_ms,
            str(error),
        )

        raise HTTPException(
            status_code=500,
            detail=str(error),
        )

    except Exception:
        duration_ms = round((time.perf_counter() - start_time) * 1000, 2)

        logger.exception(
            "Ticket triage failed after %s ms",
            duration_ms,
        )

        raise HTTPException(
            status_code=502,
            detail="AI provider failed to respond",
        )