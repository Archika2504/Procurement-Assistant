import pytest

from procurement_assistant.tools.calculation_tools import (
    calculate_annual_subscription,
    calculate_budget_utilization,
    calculate_gst,
    calculate_total_cost,
)


def test_total_cost():
    assert calculate_total_cost(10, 60000)["data"]["total_cost"] == 600000


def test_gst():
    data = calculate_gst(450000, 18)["data"]
    assert data["gst_amount"] == pytest.approx(81000)
    assert data["total_amount"] == pytest.approx(531000)


def test_annual_subscription():
    assert calculate_annual_subscription(1500)["data"]["annual_cost"] == 18000


def test_budget_utilization():
    data = calculate_budget_utilization(100000, 25000)["data"]
    assert data["utilization_percentage"] == pytest.approx(25)
    assert data["remaining_budget"] == 75000


def test_budget_must_be_positive():
    assert calculate_budget_utilization(0, 10)["success"] is False
