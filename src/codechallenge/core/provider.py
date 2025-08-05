import os
from dotenv import load_dotenv

load_dotenv()

PROVIDER_URL = os.getenv("PROVIDER_URL", "") # TODO - Consider a fallback url
PROVIDER_MAX_RETRIES = int(os.getenv("PROVIDER_MAX_RETRIES", 3))
PROVIDER_RETRY_DELAY = int(os.getenv("PROVIDER_RETRY_DELAY", 2))
PROVIDER_HTTP_TIMEOUT = int(os.getenv("PROVIDER_HTTP_TIMEOUT", 10))
