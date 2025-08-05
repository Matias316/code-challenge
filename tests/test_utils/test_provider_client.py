from codechallenge.utils.provider_client import fetch_with_retries
from codechallenge.core.provider import PROVIDER_MAX_RETRIES
import pytest
import httpx
from unittest.mock import patch, Mock

@patch("codechallenge.utils.provider_client.httpx.get")
def test_fetch_with_retries_503(mock_get):
    # Create a mock response with 503 status code
    mock_response = Mock()
    mock_response.status_code = 503
    mock_response.headers = {}

    # Raise HTTPStatusError with the mocked response
    mock_get.side_effect = httpx.HTTPStatusError(
        "503 Service Unavailable",
        request=Mock(),
        response=mock_response
    )

    with pytest.raises(httpx.HTTPStatusError):
        fetch_with_retries()

    assert mock_get.call_count == PROVIDER_MAX_RETRIES

@patch("codechallenge.utils.provider_client.httpx.get")
def test_fetch_with_retries_timeout(mock_get):
    mock_get.side_effect = httpx.ReadTimeout("Request timed out")

    with pytest.raises(httpx.ReadTimeout):
        fetch_with_retries()

    assert mock_get.call_count == PROVIDER_MAX_RETRIES

@patch("codechallenge.utils.provider_client.httpx.get")
def test_fetch_with_retries_success(mock_get):
    expected_xml = "<data><test>ok</test></data>"

    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.text = expected_xml
    mock_response.raise_for_status = Mock()

    mock_get.return_value = mock_response

    result = fetch_with_retries()

    assert result == expected_xml
    mock_get.assert_called_once()
