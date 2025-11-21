import pytest
import requests

@pytest.fixture
def mock_http_server(httpserver):
    httpserver.expect_request("/test").respond_with_data("Hello, World!")
    httpserver.expect_request("/error").respond_with_json({"error": "Not Found"}, status=404)
    httpserver.expect_request("/timeout").respond_with_data("Timeout") # 模拟超时
    return httpserver


def test_get_request_success(mock_http_server):
    """
    测试GET请求成功的情况。
    覆盖逻辑分支：请求成功，状态码200。
    """
    url = mock_http_server.url_for("/test")
    response = requests.get(url)
    assert response.status_code == 200
    assert response.text == "Hello, World!"

def test_get_request_not_found(mock_http_server):
    """
    测试GET请求资源未找到的情况。
    覆盖逻辑分支：请求失败，状态码404。
    """
    url = mock_http_server.url_for("/error")
    response = requests.get(url)
    assert response.status_code == 404
    assert response.json() == {"error": "Not Found"}

def test_get_request_timeout():
    """
    测试GET请求超时的情况。
    覆盖逻辑分支：请求超时。
    """
    with pytest.raises(requests.exceptions.Timeout):
        requests.get("http://192.0.2.1", timeout=0.1)