import sys
import os
from unittest.mock import MagicMock

# ---- Mock OpenAI with valid behavior ----
class MockAPIError(Exception):
    pass

mock_openai = MagicMock()
mock_openai.APIError = MockAPIError

# Mock response structure returned by OpenAI
mock_completion = MagicMock()
mock_completion.choices = [
    MagicMock(message=MagicMock(content="This is a mock explanation"))
]

mock_client = MagicMock()
mock_client.chat.completions.create.return_value = mock_completion

mock_openai.OpenAI.return_value = mock_client

sys.modules["openai"] = mock_openai

# ---- Add project root to path ----
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_root_endpoint():
    response = client.get("/")
    assert response.status_code == 200


def test_explain_endpoint():
    response = client.post(
        "/explain",
        json={"concept": "What is FastAPI?"}
    )
    assert response.status_code == 200
    assert "explanation" in response.json()