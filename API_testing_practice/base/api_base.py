import requests
import logging
from typing import Optional, Dict, Any
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


class APIBase:
    def __init__(self, base_url: str, auth_token: Optional[str] = None, timeout: int = 10):
        self.base_url = base_url.rstrip('/')
        self.auth_token = auth_token
        self.timeout = timeout
        self.session = self._create_session()
        self.log = logging.getLogger(__name__)

    def _create_session(self) -> requests.Session:
        session = requests.Session()
        retries = Retry(total=3, backoff_factor=0.5, status_forcelist=[429, 500, 502, 503, 504])
        adapter = HTTPAdapter(max_retries=retries)
        session.mount('http://', adapter)
        session.mount('https://', adapter)

        if self.auth_token:
            session.headers.update({'Authorization': f'Bearer {self.auth_token}'})
        return session

    def _request(self, method: str, endpoint: str, **kwargs) -> tuple[Dict[str, Any], int]:
        """Returns (data, status_code) tuple for test compatibility."""
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        kwargs.setdefault('timeout', self.timeout)

        # Handle payload -> json conversion
        if 'payload' in kwargs:
            kwargs['json'] = kwargs.pop('payload')

        self.log.debug(f"{method} {url}")
        response = self.session.request(method, url, **kwargs)

        try:
            data = response.json()
        except requests.exceptions.JSONDecodeError:
            data = {}

        self.log.info(f"{method.upper()} {url} -> {response.status_code}")
        return data, response.status_code

    def get(self, endpoint: str, **kwargs) -> tuple[Dict[str, Any], int]:
        return self._request('GET', endpoint, **kwargs)

    def post(self, endpoint: str, **kwargs) -> tuple[Dict[str, Any], int]:
        return self._request('POST', endpoint, **kwargs)

    def put(self, endpoint: str, **kwargs) -> tuple[Dict[str, Any], int]:
        return self._request('PUT', endpoint, **kwargs)

    def patch(self, endpoint: str, **kwargs) -> tuple[Dict[str, Any], int]:
        return self._request('PATCH', endpoint, **kwargs)

    def delete(self, endpoint: str, **kwargs) -> tuple[Dict[str, Any], int]:
        return self._request('DELETE', endpoint, **kwargs)

    def close(self) -> None:
        self.session.close()

'''
base file for http methods i have written
'''