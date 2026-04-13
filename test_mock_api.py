"""Mock external API test — simulates calling an external payment gateway."""
from unittest.mock import patch, MagicMock


def fake_payment_response():
    return {"status": "success", "transaction_id": "TXN123", "amount": 49.99}


@patch("requests.post")
def test_mock_external_payment(mock_post, client, init_db):
    """Mock an external payment API call."""
    mock_post.return_value = MagicMock(
        status_code=200,
        json=MagicMock(return_value=fake_payment_response())
    )

    import requests
    resp = requests.post("https://api.payment.com/charge", json={
        "amount": 49.99, "card": "4111111111111111"
    })

    assert resp.status_code == 200
    data = resp.json()
    assert data["status"] == "success"
    assert data["transaction_id"] == "TXN123"
    mock_post.assert_called_once()


@patch("requests.get")
def test_mock_external_shipping(mock_get, client, init_db):
    """Mock an external shipping rates API."""
    mock_get.return_value = MagicMock(
        status_code=200,
        json=MagicMock(return_value={
            "carrier": "FedEx", "rate": 5.99, "days": 3
        })
    )

    import requests
    resp = requests.get("https://api.shipping.com/rates?zip=10001")

    assert resp.status_code == 200
    data = resp.json()
    assert data["carrier"] == "FedEx"
    assert data["rate"] == 5.99
    mock_get.assert_called_once()
