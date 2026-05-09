orders = {}


def create_order(order_id, amount):

    orders[order_id] = {
        "orderId": order_id,
        "amount": amount,
        "status": "PENDING"
    }

    return orders[order_id]


def get_order(order_id):
    return orders.get(order_id)


def update_order(order_id, status):

    if order_id not in orders:
        return None

    orders[order_id]["status"] = status

    return orders[order_id]
