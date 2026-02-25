from flask import Blueprint, request, jsonify
from app import db
from app.models.product import Product

# Blueprint = group of routes (modular routing)
product_bp = Blueprint("products", __name__)

@product_bp.route("/products", methods=["POST"])
def create_product():
    data = request.get_json()

    name = data.get("name")
    total_stock = data.get("total_stock")

    if not name or total_stock is None:
        return {"error": "name and total_stock are required"}, 400

    if total_stock < 0:
        return {"error": "total_stock cannot be negative"}, 400

    # available_stock = total_stock initially
    product = Product(
        name=name,
        total_stock=total_stock,
        available_stock=total_stock
    )

    db.session.add(product)
    db.session.commit()

    return {
        "id": product.id,
        "name": product.name,
        "total_stock": product.total_stock,
        "available_stock": product.available_stock
    }, 201
from app.models.reservation import Reservation


@product_bp.route("/reserve", methods=["POST"])
@product_bp.route("/reserve", methods=["POST"])
def create_reservation():
    data = request.get_json()

    product_id = data.get("product_id")
    quantity = data.get("quantity")

    if not product_id or not quantity:
        return {"error": "product_id and quantity are required"}, 400

    if quantity <= 0:
        return {"error": "quantity must be positive"}, 400

    try:
        product = Product.query.get(product_id)

        if not product:
            return {"error": "Product not found"}, 404

        if product.available_stock < quantity:
            return {"error": "Not enough stock available"}, 400

        product.available_stock -= quantity

        reservation = Reservation(
            product_id=product.id,
            quantity=quantity,
            status="PENDING"
        )

        db.session.add(reservation)
        db.session.commit()

        return {
            "reservation_id": reservation.id,
            "product_id": reservation.product_id,
            "quantity": reservation.quantity,
            "status": reservation.status
        }, 201

    except Exception as e:
        db.session.rollback()
        return {"error": str(e)}, 500


@product_bp.route("/reserve/<int:reservation_id>/confirm", methods=["POST"])
def confirm_reservation(reservation_id):
    reservation = Reservation.query.get(reservation_id)

    if not reservation:
        return {"error": "Reservation not found"}, 404

    if reservation.status != "PENDING":
        return {"error": "Only PENDING reservations can be confirmed"}, 400

    reservation.status = "CONFIRMED"
    db.session.commit()

    return {
        "reservation_id": reservation.id,
        "status": reservation.status
    }

@product_bp.route("/reserve/<int:reservation_id>/cancel", methods=["POST"])
def cancel_reservation(reservation_id):
    reservation = Reservation.query.get(reservation_id)

    if not reservation:
        return {"error": "Reservation not found"}, 404

    if reservation.status != "PENDING":
        return {"error": "Only PENDING reservations can be cancelled"}, 400

    product = Product.query.get(reservation.product_id)

    # Restore stock
    product.available_stock += reservation.quantity

    reservation.status = "CANCELLED"

    db.session.commit()

    return {
        "reservation_id": reservation.id,
        "status": reservation.status
    }


@product_bp.route("/products", methods=["GET"])
def list_products():
    products = Product.query.all()  # get all rows from DB

    result = []

    for product in products:
        result.append({
            "id": product.id,
            "name": product.name,
            "total_stock": product.total_stock,
	    "available_stock": product.available_stock
        })

    return jsonify(result)

@product_bp.route("/reservations", methods=["GET"])
def list_reservations():
    reservations = Reservation.query.all()

    result = []

    for r in reservations:
        product = Product.query.get(r.product_id)

        result.append({
            "id": r.id,
            "product_id": r.product_id,
            "product_name": product.name if product else "Unknown",
            "quantity": r.quantity,
            "status": r.status,
            "created_at": r.created_at
        })

    return jsonify(result)


@product_bp.route("/reservations/<int:reservation_id>", methods=["GET"])
def get_reservation(reservation_id):
    reservation = Reservation.query.get(reservation_id)

    if not reservation:
        return {"error": "Reservation not found"}, 404

    return {
        "id": reservation.id,
        "product_id": reservation.product_id,
        "quantity": reservation.quantity,
        "status": reservation.status,
        "created_at": reservation.created_at
    }
