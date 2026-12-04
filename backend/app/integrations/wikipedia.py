import logging

import httpx

logger = logging.getLogger(__name__)

WIKIPEDIA_URL = "https://en.wikipedia.org/w/api.php"


def get_destination_info(
    destination: str,
) -> dict | None:

    try:
        response = httpx.get(
            WIKIPEDIA_URL,
            params={
                "action": "query",
                "generator": "search",
                "gsrsearch": destination,
                "gsrlimit": 1,
                "gsrnamespace": 0,
                "prop": "extracts|info",
                "exintro": 1,
                "explaintext": 1,
                "inprop": "url",
                "format": "json",
                "formatversion": 2,
            },
            headers={
                "User-Agent": ("TripPlanner/0.1 (Educational travel planning project)"),
            },
            timeout=10.0,
        )

        response.raise_for_status()

        pages = response.json().get("query", {}).get("pages", [])

        if not pages:
            return None

        page = pages[0]

        extract = page.get("extract", "").strip()

        if not extract:
            return None

        return {
            "title": page.get("title", destination),
            "summary": extract[:1800],
            "url": page.get("fullurl", ""),
            "source": "Wikipedia",
        }

    except (
        httpx.HTTPError,
        ValueError,
        KeyError,
    ) as exc:
        logger.warning(
            "Wikipedia unavailable: %s",
            type(exc).__name__,
        )

        return None
