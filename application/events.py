from domain.entities import OrderPlaced
from domain.interfaces import IOrderEventPublisher, IOrderObserver


class OrderEventPublisher(IOrderEventPublisher):
    def __init__(self) -> None:
        self._observers: list[IOrderObserver] = []

    def subscribe(self, observer: IOrderObserver) -> None:
        if observer not in self._observers:
            self._observers.append(observer)

    def unsubscribe(self, observer: IOrderObserver) -> None:
        if observer in self._observers:
            self._observers.remove(observer)

    def notify(self, event: OrderPlaced) -> None:
        for observer in list(self._observers):
            observer.update(event)
