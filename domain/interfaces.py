from abc import ABC, abstractmethod
from .entities import Order, Customer, OrderPlaced


class IOrderRepository(ABC):
    @abstractmethod
    def check_stock(self, product_id: str, quantity: int) -> bool:
        pass

    @abstractmethod
    def save_order(self, order: Order) -> None:
        pass

    @abstractmethod
    def get_customer(self, customer_id: str) -> Customer:
        pass


class IOrderObserver(ABC):
    @abstractmethod
    def update(self, event: OrderPlaced) -> None:
        pass


class IOrderEventPublisher(ABC):
    @abstractmethod
    def subscribe(self, observer: IOrderObserver) -> None:
        pass

    @abstractmethod
    def unsubscribe(self, observer: IOrderObserver) -> None:
        pass

    @abstractmethod
    def notify(self, event: OrderPlaced) -> None:
        pass


class IPaymentProcessor(ABC):
    @abstractmethod
    def process(self, amount: float, details: dict) -> bool: ...
