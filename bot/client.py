#Handles communication with exchange APIs.
import time
import hmac
import hashlib
import requests
from urllib.parse import urlencode
from typing import Dict, Any, Optional

class BinanceFuturesClient:
    def __init__(self, api_key: str, api_secret: str, testnet: bool = True):
        self.api_key = api_key
        self.api_secret = api_secret
        
        # Testnet URL is different from production URL
        if testnet:
            self.base_url = "https://testnet.binancefuture.com"
        else:
            self.base_url = "https://fapi.binance.com"
            
        # We use a session to reuse HTTP connections (faster!)
        self.session = requests.Session()
        # Binance requires your API key inside every request header
        self.session.headers.update({
            "X-MBX-APIKEY": self.api_key
        })

    def _generate_signature(self, query_string: str) -> str:
        """Securely signs a request using your API Secret."""
        return hmac.new(
            self.api_secret.encode("utf-8"),
            query_string.encode("utf-8"),
            hashlib.sha256
        ).hexdigest()

    def send_signed_request(self, method: str, endpoint: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Sends a request to Binance, injecting the timestamp and signature automatically."""
        if params is None:
            params = {}
            
        # Binance requires a timestamp for security (to prevent replay attacks)
        params["timestamp"] = int(time.time() * 1000)
        
        # Convert dictionary to query string (e.g., symbol=BTCUSDT&side=BUY)
        query_string = urlencode(params)
        
        # Generate the required signature and attach it to the query string
        signature = self._generate_signature(query_string)
        query_string += f"&signature={signature}"
        
        # Build the final URL
        url = f"{self.base_url}{endpoint}?{query_string}"
        
        # Send the GET/POST request
        response = self.session.request(method, url)
        
        # Check for HTTP errors and try to extract the specific Binance error message
        try:
            response.raise_for_status()
        except requests.exceptions.HTTPError as e:
            try:
                error_msg = response.json()
                raise Exception(f"Binance API Error: {error_msg}")
            except Exception:
                raise Exception(f"Binance API Raw Error ({response.status_code}): {response.text}")
        
        return response.json()
