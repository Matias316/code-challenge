import httpx
from time import sleep
from codechallenge.core.logger import logger
from codechallenge.core.provider import PROVIDER_URL, PROVIDER_MAX_RETRIES, PROVIDER_RETRY_DELAY, PROVIDER_HTTP_TIMEOUT

RETRYABLE_STATUSES = {500, 502, 503, 504, 429}


def fetch_with_retries(url: str = PROVIDER_URL, max_retries: int = PROVIDER_MAX_RETRIES, delay: int = PROVIDER_RETRY_DELAY) -> str:
    
    # Store last exception found during fetch
    last_exception = None

    for attempt in range(1, max_retries + 1):
        try:
            response = httpx.get(url, timeout=PROVIDER_HTTP_TIMEOUT)
            response.raise_for_status()
            logger.info("Successfully fetched XML from provider.")
            return response.text
        except httpx.HTTPStatusError as exc:
            status = exc.response.status_code
            last_exception = exc

            if status not in RETRYABLE_STATUSES:
                logger.error(f"HTTP {status} is not retryable. Aborting.")
                raise

            wait_time = int(exc.response.headers.get("Retry-After", delay * attempt)) if status == 429 else delay * attempt
            logger.warning(f"HTTP {status} on attempt {attempt}. Retrying in {wait_time}s...")

        except httpx.RequestError as exc:
            logger.warning(f"Request error on attempt {attempt}: {exc}")
            last_exception = exc

            wait_time = delay * attempt

        if attempt < max_retries:
            sleep(wait_time)
        
    
    logger.error("Max retries exceeded while fetching data.")
    if last_exception:
        raise last_exception
    else:
        raise RuntimeError("Failed without catching an exception.")