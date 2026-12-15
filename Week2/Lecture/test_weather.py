from unittest.mock import MagicMock, patch

import pytest
import requests
from weather import get_temperature


@pytest.fixture
def mock_response():
    response = MagicMock()
    response.status_code = 200
    response.json.return_value = {
        "city": "heidelberg",
        "current": {
            "temperature_2m": 7.8,
            "time": "2026-12-14T19:30",
        },
    }
    response.raise_for_status.return_value = None
    return response


def test_get_temperature_happy_flow(mock_response):
    with patch("weather.requests.get", return_value=mock_response):
        result = get_temperature("heidelberg", 49.4, 8.67)

    assert result["city"] == "heidelberg"
    assert result["time"] == "2026-12-14T19:30"


def test_get__network_error():
    with patch(
        "weather.requests.get", side_effect=requests.ConnectionError("no network")
    ):
        with pytest.raises(requests.ConnectionError):
            get_temperature("heidelberg", 32, 24)


def test_get_temperature_http_500():
    bad_response = MagicMock()
    bad_response.raise_for_status.side_effect = requests.HTTPError("500 Server Error")

    with patch("weather.requests.get", return_value=bad_response):
        with pytest.raises(requests.HTTPError):
            get_temperature("heidelberg", 32, 40)
