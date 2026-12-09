from unittest.mock import Mock
import pytest
from application.events import OrderEventPublisher
from application.use_cases import PlaceOrderUseCase
from domain.entities import Customer, OrderItem, OrderPlaced


def test_place_order_notifies_all_subscribed_observers():
    # Arrange
    mock_repo = Mock()
    mock_repo.check_stock.return_value = True
    mock_repo.get_customer.return_value = Customer(id="cust_123", email="test@example.com")

    email_observer = Mock()
    sms_observer = Mock()

    publisher = OrderEventPublisher()
    publisher.subscribe(email_observer)
    publisher.subscribe(sms_observer)

    use_case = PlaceOrderUseCase(mock_repo, publisher)

    # Act
    order_id = use_case.execute("cust_123", [{"product_id": "p1", "quantity": 1}])

    # Assert
    assert order_id is not None
    mock_repo.save_order.assert_called_once()

    expected_event = OrderPlaced(
        order_id=order_id,
        customer_id="cust_123",
        customer_email="test@example.com",
        items=[OrderItem(product_id="p1", quantity=1)],
    )
    email_observer.update.assert_called_once_with(expected_event)
    sms_observer.update.assert_called_once_with(expected_event)


def test_unsubscribed_observer_is_not_notified():
    mock_repo = Mock()
    mock_repo.check_stock.return_value = True
    mock_repo.get_customer.return_value = Customer(id="cust_123", email="test@example.com")

    observer = Mock()
    publisher = OrderEventPublisher()
    publisher.subscribe(observer)
    publisher.unsubscribe(observer)

    use_case = PlaceOrderUseCase(mock_repo, publisher)
    use_case.execute("cust_123", [{"product_id": "p1", "quantity": 1}])

    observer.update.assert_not_called()


def test_insufficient_stock_does_not_notify_observers():
    mock_repo = Mock()
    mock_repo.check_stock.return_value = False

    observer = Mock()
    publisher = OrderEventPublisher()
    publisher.subscribe(observer)

    use_case = PlaceOrderUseCase(mock_repo, publisher)

    with pytest.raises(ValueError, match="Insufficient stock"):
        use_case.execute("cust_123", [{"product_id": "p1", "quantity": 99}])

    mock_repo.save_order.assert_not_called()
    observer.update.assert_not_called()
