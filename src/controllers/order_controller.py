from fastapi import APIRouter, HTTPException

from src.services.order_service import (
    create_order,
    get_order,
    update_order
)

router = APIRouter()


@router.post("/")
def create(data: dict):

    order_id = data.get("orderId")
    amount = data.get("amount")

    if not order_id or not amount:
        raise HTTPException(
            status_code=400,
            detail="Invalid request"
        )

    return create_order(order_id, amount)


@router.get("/{order_id}")
def fetch(order_id: str):

    order = get_order(order_id)

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    return order


@router.put("/{order_id}")
def update(order_id: str, data: dict):

    status = data.get("status")

    order = update_order(order_id, status)

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    return order
