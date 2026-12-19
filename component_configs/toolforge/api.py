import requests
from requests.adapters import HTTPAdapter
from requests.exceptions import HTTPError
from urllib3.util import Retry

from component_configs.settings import USER_AGENT

session = requests.Session()
session.headers.update({"User-Agent": USER_AGENT})
session.mount(
    "https://",
    HTTPAdapter(max_retries=Retry(total=5, backoff_factor=1, status_forcelist=[502, 503, 504])),
)


def raise_for_status_with_no_url(response: requests.Response) -> None:
    if 400 <= response.status_code < 500:
        raise HTTPError(f"{response.status_code} Client Error: {response.reason}", response=response)

    elif 500 <= response.status_code < 600:
        raise HTTPError(f"{response.status_code} Server Error: {response.reason}", response=response)
