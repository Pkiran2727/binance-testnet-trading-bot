import os
import time
import hmac
import hashlib
import requests
from dotenv import load_dotenv
from typing import Dict, Any, Optional

from .logging_config import logger

load_dotenv()

class BinanceFuturesClient:
    BASE_URL = "https://testnet.binancefuture.com"
    
    def __init__(self):
        self.api_key = os.getenv("BINANCE_TESTNET_API_KEY")
        self.api_secret = os.getenv("BINANCE_TESTNET_API_SECRET")
        
        if not self.api_key or not self.api_secret:
            logger.error("API keys missing from environment variables (.env)")
            raise ValueError("BINANCE_TESTNET_API_KEY and BINANCE_TESTNET_API_SECRET must be set")
            
        self.session = requests.Session()
        self.session.headers.update({
            "X-MBX-APIKEY": self.api_key
        })
        logger.info("BinanceFuturesClient initialized with Testnet configuration.")

    def _generate_signature(self, query_string: str) -> str:
        return hmac.new(
            self.api_secret.encode('utf-8'),
            query_string.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()
        
    def _send_request(self, method: str, endpoint: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        params = params or {}
        params['timestamp'] = int(time.time() * 1000)
        
        # We need to structure the query string
        query_string = '&'.join([f"{k}={v}" for k, v in params.items()])
        signature = self._generate_signature(query_string)
        
        params['signature'] = signature
        url = f"{self.BASE_URL}{endpoint}"
        
        logger.info(f"Sending {method} request to {endpoint}")
        
        try:
            if method == 'GET':
                response = self.session.get(url, params=params, timeout=10)
            elif method == 'POST':
                response = self.session.post(url, data=params, timeout=10)
            elif method == 'DELETE':
                response = self.session.delete(url, params=params, timeout=10)
            else:
                raise ValueError(f"Unsupported HTTP method: {method}")
                
            response.raise_for_status()
            logger.info(f"Response received from {endpoint} [{response.status_code}]")
            return response.json()
            
        except requests.exceptions.HTTPError as err:
            logger.error(f"HTTP error occurred: {err} - Response body: {err.response.text}")
            raise
        except requests.exceptions.RequestException as err:
            logger.error(f"Network error occurred: {err}")
            raise
        except Exception as err:
            logger.error(f"Unexpected error occurred: {err}")
            raise
