
import json
import os
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError


def search_jooble_jobs(keywords, location="India", page=1):
    api_key = os.getenv("JOOBLE_API_KEY")

    if not api_key:
        raise RuntimeError("JOOBLE_API_KEY is missing from .env")

    if not keywords or not keywords.strip():
        return []

    payload = {
        "keywords": keywords.strip(),
        "location": (location or "India").strip(),
        "page": page
    }

    request = Request(
        f"https://in.jooble.org/api/{api_key}",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        with urlopen(request, timeout=20) as response:
            data = json.loads(response.read().decode("utf-8"))

    except HTTPError as error:
        raise RuntimeError(f"Jooble API error: HTTP {error.code}")

    except (URLError, TimeoutError) as error:
        raise RuntimeError(f"Unable to connect to Jooble: {error}")

    except (ValueError, UnicodeDecodeError):
        raise RuntimeError("Jooble returned an invalid response.")

    jobs = []

    for item in data.get("jobs", []):
        link = item.get("link", "")

        if not link.startswith("https://"):
            continue

        jobs.append({
            "title": item.get("title") or "Untitled",
            "company": item.get("company") or "Not specified",
            "location": item.get("location") or location,
            "job_type": item.get("type") or "Not specified",
            "description": item.get("snippet") or "",
            "salary": item.get("salary") or "",
            "source": item.get("source") or "Jooble",
            "source_url": link,
            "updated": item.get("updated") or ""
        })

    return jobs
