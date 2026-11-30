from unittest.mock import patch
from agent import route_email


def test_billing():
    with patch("agent.classify_email", return_value="billing"):
        result = route_email("I was charged twice")
        assert result == "Billing department"





def test_billing_with_whitespace():
    with patch("agent.classify_email", return_value="billing "):
        result = route_email("I was charged twice")
        assert result == "Billing department"

                #py -m pytest test_agent.py -v
