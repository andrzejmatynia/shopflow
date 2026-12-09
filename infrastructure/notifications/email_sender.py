from domain.entities import OrderPlaced
from domain.interfaces import IOrderObserver


class EmailSender(IOrderObserver):
    def update(self, event: OrderPlaced) -> None:
        # In production, integrate with SMTP or a service like SendGrid
        print(f"[EMAIL] Sent to {event.customer_email}: Order {event.order_id} confirmed!")
