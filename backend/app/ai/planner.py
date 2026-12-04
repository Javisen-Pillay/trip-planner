import json
import logging

from groq import BadRequestError
from langchain_core.exceptions import OutputParserException
from langchain_core.messages import HumanMessage, SystemMessage
from pydantic import ValidationError

from app.ai.llm import get_llm
from app.ai.prompts import PLANNING_PROMPT
from app.schemas.itinerary import Itinerary
from app.schemas.trip import TripRequest

logger = logging.getLogger(__name__)


def generate_itinerary(
    trip: TripRequest,
    research: str = "",
) -> Itinerary:
    llm = get_llm().bind(
        response_format={"type": "json_object"},
    )

    duration = (trip.endDate - trip.startDate).days + 1

    schema = json.dumps(Itinerary.model_json_schema())

    system_prompt = f"""
{PLANNING_PROMPT}

Return only a valid JSON object.
Do not include markdown or additional explanations.

Required JSON schema:
{schema}
"""

    user_prompt = f"""
Destination: {trip.destination}
Departure city: {trip.departureCity}
Start date: {trip.startDate}
End date: {trip.endDate}
Duration: {duration} days
Total budget: {trip.budget} CAD
Number of travelers: {trip.travelers}
Interests: {", ".join(trip.interests)}

Research context:
{research[:2500]}

Generate exactly {duration} days.
Include exactly two activities per day.
Keep descriptions short.
Include no more than four travel tips.

Include estimated round-trip transportation
from the departure city to the destination.

All costs must cover the entire travel group.
Do not artificially reduce costs to fit the budget.
Clearly acknowledge if the budget is insufficient.

All prices are unverified estimates.

Return one complete JSON itinerary object.
"""

    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_prompt),
    ]

    for attempt in range(2):
        try:
            response = llm.invoke(messages)

            return Itinerary.model_validate_json(
                response.content,
            )

        except (
            BadRequestError,
            OutputParserException,
            ValidationError,
        ) as exc:
            logger.warning(
                "Itinerary generation attempt %s failed: %s",
                attempt + 1,
                type(exc).__name__,
            )

            if attempt == 1:
                raise

            messages.append(
                HumanMessage(
                    content=(
                        "The previous response was invalid. "
                        "Return one complete valid JSON object "
                        "matching the required schema. "
                        "Keep all descriptions concise."
                    )
                )
            )

    raise RuntimeError("Itinerary generation failed.")
