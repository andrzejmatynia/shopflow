from application.events import OrderEventPublisher
from application.use_cases import PlaceOrderUseCase
from infrastructure.repositories.sqlite_repo import SqliteOrderRepository
from infrastructure.notifications.email_sender import EmailSender
from infrastructure.notifications.sms_sender import SmsSender

if __name__ == "__main__":
    # Wire dependencies at the boundary
    repo = SqliteOrderRepository()
    event_publisher = OrderEventPublisher()
    event_publisher.subscribe(EmailSender())
    event_publisher.subscribe(SmsSender())

    use_case = PlaceOrderUseCase(repo, event_publisher)

    try:
        order_id = use_case.execute("cust_123", [{"product_id": "p1", "quantity": 1}])
        print(f"Order placed successfully: {order_id}")
    except Exception as e:
        print(f"Error: {e}")
