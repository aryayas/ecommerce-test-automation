"""Thin wrapper around requests for the Automation Exercise REST API.

Note: this API returns the body as JSON text but with an HTML content-type,
and it often returns HTTP 200 even for errors, putting the real code in the
body as `responseCode`. ApiResponse exposes both so tests can check each one.
"""

import json
import time
from dataclasses import dataclass

import requests

from config.config import Config
from utils.logger import get_logger


@dataclass
class ApiResponse:
    http_status: int
    body: dict
    elapsed_ms: int
    raw: requests.Response

    @property
    def response_code(self):
        return self.body.get("responseCode")

    @property
    def message(self):
        return self.body.get("message")


class ApiClient:
    def __init__(self, base_url: str = Config.API_BASE_URL, timeout: int = Config.API_TIMEOUT):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": "ecommerce-test-automation/1.0 (Yash Arya)"})
        self.log = get_logger("ApiClient")

    def _request(self, method: str, path: str, **kwargs) -> ApiResponse:
        url = f"{self.base_url}/{path.lstrip('/')}"
        start = time.perf_counter()
        resp = self.session.request(method, url, timeout=self.timeout, **kwargs)
        elapsed_ms = int((time.perf_counter() - start) * 1000)

        try:
            body = json.loads(resp.text)
        except ValueError:
            self.log.error(f"{method} {url} returned non-JSON body")
            body = {}

        self.log.info(
            f"{method} {url} -> HTTP {resp.status_code}, responseCode {body.get('responseCode')}, {elapsed_ms} ms"
        )
        return ApiResponse(resp.status_code, body, elapsed_ms, resp)

    def get(self, path, params=None):
        return self._request("GET", path, params=params)

    def post(self, path, data=None):
        return self._request("POST", path, data=data)

    def put(self, path, data=None):
        return self._request("PUT", path, data=data)

    def delete(self, path, data=None):
        return self._request("DELETE", path, data=data)

    # ---------- endpoint helpers ----------
    def create_account(self, user: dict) -> ApiResponse:
        fields = [
            "name", "email", "password", "title", "birth_date", "birth_month", "birth_year",
            "firstname", "lastname", "company", "address1", "address2", "country",
            "zipcode", "state", "city", "mobile_number",
        ]
        return self.post("createAccount", data={f: user[f] for f in fields})

    def delete_account(self, email: str, password: str) -> ApiResponse:
        return self.delete("deleteAccount", data={"email": email, "password": password})

    def verify_login(self, email: str, password: str) -> ApiResponse:
        return self.post("verifyLogin", data={"email": email, "password": password})
