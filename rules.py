from data import ORDERS

def get_order(order_id, customer_id):
    order = ORDERS.get(order_id)
    # A customer can only see their own orders
    return order if order and order["customer"] == customer_id else None

def decide(order, issue, item):
    """Business rules live in code, so the LLM can never change money decisions."""
    if order is None:
        return "escalate", 0, "Order not found for this customer"
    if issue not in ("missing", "damaged", "late"):
        return "escalate", 0, "Complaint is unclear"
    if order["hours_ago"] > 24:
        return "reject", 0, "Raised after 24 hours"
    if order["past_refunds"] >= 3:
        return "escalate", 0, "Many past refunds"
    if issue == "late":
        if order["late_min"] > 30:
            return "refund", order["fee"], "More than 30 minutes late"
        return "reject", 0, "Not more than 30 minutes late"
    if item not in order["items"]:
        return "escalate", 0, "Item not found in order"
    price = order["items"][item]
    if price > 500:
        return "escalate", price, "High value item"
    if issue == "missing":
        return "refund", price, "Item missing"
    return "replace", price, "Item damaged"
