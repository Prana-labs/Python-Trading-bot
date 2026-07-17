import os
import time
import hmac
import hashlib
import urllib.parse
import requests
from bot.logging_config import logger

class BinanceClient:
    def __init__(self, api_key=None, api_secret=None, base_url=None):
        self.api_key = api_key or os.getenv("BINANCE_API_KEY")
        self.api_secret = api_secret or os.getenv("BINANCE_API_SECRET")
        self.base_url = base_url or "https://testnet.binancefuture.com"
        
    def _sign(self, query_string):
        if not self.api_secret:
            raise ValueError("API Secret is required for signing requests.")
        return hmac.new(
            self.api_secret.encode("utf-8"),
            query_string.encode("utf-8"),
            hashlib.sha256
        ).hexdigest()
        
    def place_order(self, symbol, side, order_type, quantity, price=None, mock=False):
        """
        Places a market or limit order on Binance Futures Testnet (USDT-M).
        """
        # If mock mode is active, simulate a successful order response.
        if mock or not self.api_key or not self.api_secret:
            if not mock:
                logger.warning("API credentials missing. Falling back to MOCK mode.")
            logger.info(f"[MOCK] Placing order: {side} {quantity} {symbol} ({order_type} @ {price or 'MARKET'})")
            # Return a mock response mimicking the actual Binance Futures API response
            mock_response = {
                "orderId": 123456789,
                "symbol": symbol,
                "status": "NEW" if order_type == "LIMIT" else "FILLED",
                "clientOrderId": "mock_client_order_id_123",
                "price": str(price) if price else "0.0",
                "avgPrice": str(price) if price else "60000.0",
                "origQty": str(quantity),
                "executedQty": str(quantity) if order_type == "MARKET" else "0.0",
                "side": side,
                "type": order_type,
                "timeInForce": "GTC" if order_type == "LIMIT" else "GTC"
            }
            logger.info(f"[MOCK] Response: {mock_response}")
            return mock_response

        # Build parameters
        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
            "timestamp": int(time.time() * 1000)
        }
        
        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"
            
        # URL encode params to generate the query string for signing
        query_string = urllib.parse.urlencode(params)
        signature = self._sign(query_string)
        
        # Append signature
        query_string += f"&signature={signature}"
        
        url = f"{self.base_url}/fapi/v1/order"
        headers = {
            "X-MBX-APIKEY": self.api_key,
            "Content-Type": "application/x-www-form-urlencoded"
        }
        
        logger.info(f"API Request -> POST {url} with params: {params}")
        
        try:
            # Send the request body as query_string for POST requests
            response = requests.post(url, data=query_string, headers=headers, timeout=10)
            logger.info(f"API Response Status Code: {response.status_code}")
            
            # Log the response body
            response_json = response.json()
            logger.info(f"API Response Data: {response_json}")
            
            if response.status_code != 200:
                error_msg = response_json.get("msg", "Unknown error")
                error_code = response_json.get("code", "Unknown code")
                raise Exception(f"Binance API Error {error_code}: {error_msg}")
                
            return response_json
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Network error during API request: {e}")
            raise Exception(f"Network error: {e}")
        except Exception as e:
            logger.error(f"Error placing order: {e}")
            raise
