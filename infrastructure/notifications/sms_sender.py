from domain.entities import OrderPlaced
from domain.interfaces import IOrderObserver


class SmsSender(IOrderObserver):
    def update(self, event: OrderPlaced) -> None:
        print(f"[SMS] Sent confirmation for order {event.order_id}")
