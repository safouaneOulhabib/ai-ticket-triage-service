import time

from fastapi import APIRouter, HTTPException
from app.schemas import AskRequest, AskResponse
from app.ask_service import generate_answer
from app.logger import logger

router = APIRouter(
    prefix="/ask",
    tags=["Ask"],
)


@router.post("", response_model=AskResponse)
def ask(request: AskRequest):
    start_time = time.perf_counter()

    try:
        logger.info("Received /ask request")

        answer = generate_answer(request.question)

        duration_ms = round((time.perf_counter() - start_time) * 1000, 2)

        logger.info("Successfully generated AI answer in %s ms", duration_ms)

        return AskResponse(answer=answer)

    except ValueError as error:
        duration_ms = round((time.perf_counter() - start_time) * 1000, 2)

        logger.error(
            "Configuration error after %s ms: %s",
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
            "AI provider failed after %s ms",
            duration_ms,
        )

        raise HTTPException(
            status_code=502,
            detail="AI provider failed to respond",
        )
