from typing import Dict, Any, Optional
from .client import BinanceFuturesClient
from .logging_config import logger

class OrderService:
    def __init__(self, client: BinanceFuturesClient):
        self.client = client

    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: Optional[float] = None
    ) -> Dict[str, Any]:
        logger.info(f"Preparing to place {order_type} {side} order for {quantity} {symbol}")
        
        endpoint = "/fapi/v1/order"
        params = {
            "symbol": symbol.upper(),
            "side": side.upper(),
            "type": order_type.upper(),
            "quantity": quantity
        }
        
        if order_type.upper() == "LIMIT":
            if price is None:
                raise ValueError("Price is required for LIMIT orders.")
            params["price"] = price
            params["timeInForce"] = "GTC"  # Good Till Cancelled
            logger.info(f"Order Details -> Symbol: {symbol}, Side: {side}, Type: {order_type}, Qty: {quantity}, Price: {price}")
        else:
            logger.info(f"Order Details -> Symbol: {symbol}, Side: {side}, Type: {order_type}, Qty: {quantity}")

        try:
            response = self.client._send_request('POST', endpoint, params)
            self._log_order_response(response)
            return response
        except Exception as e:
            logger.error(f"Failed to place order: {e}")
            raise
            
    def _log_order_response(self, response: Dict[str, Any]):
        order_id = response.get("orderId")
        status = response.get("status")
        executed_qty = response.get("executedQty")
        avg_price = response.get("avgPrice")
        
        logger.info(f"Order Success! Details:")
        logger.info(f"  - Order ID     : {order_id}")
        logger.info(f"  - Status       : {status}")
        logger.info(f"  - Executed Qty : {executed_qty}")
        logger.info(f"  - Average Price: {avg_price}")
