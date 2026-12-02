def calculate_total_cost(
    quantity: int,
    unit_price: float
) -> dict:
    total = quantity * unit_price

    return {
        "success": True,
        "data": {
            "quantity": quantity,
            "unit_price": unit_price,
            "total_cost": total
        }
    }


def calculate_gst(
    amount: float,
    gst_rate: float
) -> dict:
    gst_amount = amount * (gst_rate / 100)
    total_amount = amount + gst_amount

    return {
        "success": True,
        "data": {
            "amount": amount,
            "gst_rate": gst_rate,
            "gst_amount": gst_amount,
            "total_amount": total_amount
        }
    }


def calculate_annual_subscription(
    monthly_cost: float
) -> dict:
    annual_cost = monthly_cost * 12

    return {
        "success": True,
        "data": {
            "monthly_cost": monthly_cost,
            "annual_cost": annual_cost
        }
    }


def calculate_budget_utilization(
    budget: float,
    spent: float
) -> dict:
    if budget <= 0:
        return {
            "success": False,
            "message": "Budget must be greater than zero."
        }

    utilization_percentage = (spent / budget) * 100
    remaining_budget = budget - spent

    return {
        "success": True,
        "data": {
            "budget": budget,
            "spent": spent,
            "remaining_budget": remaining_budget,
            "utilization_percentage": utilization_percentage
        }
    }