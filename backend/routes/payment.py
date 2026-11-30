from flask import Blueprint, request, jsonify, current_app
from extensions import db
from models import Order, Payment, User
from flask_jwt_extended import jwt_required, get_jwt_identity
import requests
import uuid
import re
import os


payment_bp = Blueprint("payment", __name__)


def cashfree_headers():
    return {
        "x-client-id": current_app.config["CASHFREE_CLIENT_ID"],
        "x-client-secret": current_app.config["CASHFREE_CLIENT_SECRET"],
        "x-api-version": current_app.config["CASHFREE_API_VERSION"],
        "Content-Type": "application/json"
    }


def cashfree_request(method, endpoint, **kwargs):
    base_url = current_app.config["CASHFREE_BASE_URL"]

    return requests.request(
        method,
        f"{base_url}{endpoint}",
        headers=cashfree_headers(),
        timeout=20,
        **kwargs
    )


# CREATE CASHFREE PAYMENT ORDER
@payment_bp.route("/<int:order_id>", methods=["POST"])
@jwt_required()
def create_payment(order_id):

    current_user_id = int(get_jwt_identity())

    order = Order.query.filter_by(
        id=order_id,
        user_id=current_user_id
    ).first()

    if not order:
        return jsonify({"message": "Order not found"}), 404

    if order.status == "cancelled":
        return jsonify({
            "message": "Cannot pay for a cancelled order"
        }), 400

    if order.payment_status == "paid":
        return jsonify({
            "message": "Order is already paid"
        }), 400

    user = db.session.get(User, current_user_id)

    if not user:
        return jsonify({"message": "User not found"}), 404

    if not user.phone:
        return jsonify({
            "message": "Please add your phone number to your profile before checkout"
        }), 400

    phone = re.sub(r"\D", "", user.phone)

    if len(phone) == 12 and phone.startswith("91"):
        phone = phone[2:]

    if len(phone) != 10:
        return jsonify({
            "message": "Please update your profile with a valid 10-digit phone number"
        }), 400

    client_id = current_app.config.get("CASHFREE_CLIENT_ID")
    client_secret = current_app.config.get("CASHFREE_CLIENT_SECRET")

    if not client_id or not client_secret:
        return jsonify({
            "message": "Cashfree configuration is incomplete"
        }), 500

    payment = Payment.query.filter_by(
        order_id=order_id
    ).first()

    if payment and payment.status == "success":
        return jsonify({
            "message": "Payment is already completed"
        }), 400

    cashfree_order_id = (
        f"vex_{order.id}_{uuid.uuid4().hex[:12]}"
    )

    payload = {
        "order_id": cashfree_order_id,
        "order_amount": round(float(order.total_amount), 2),
        "order_currency": "INR",
        "customer_details": {
            "customer_id": str(user.id),
            "customer_name": user.full_name,
            "customer_email": user.email,
            "customer_phone": phone
        },
        "order_meta": {
            "return_url": (
                f"{os.environ.get('FRONTEND_URL', 'http://localhost:5173').rstrip('/')}/payment/return"
                f"?order_id={order.id}"
                    )
                }
}

    try:
        response = cashfree_request(
            "POST",
            "/orders",
            json=payload
        )

        if response.status_code not in (200, 201):
            current_app.logger.error(
                "Cashfree order creation failed with status %s",
                response.status_code
            )

            return jsonify({
                "message": "Unable to create Cashfree payment order"
            }), 502

        cashfree_data = response.json()

        payment_session_id = cashfree_data.get(
            "payment_session_id"
        )

        if not payment_session_id:
            return jsonify({
                "message": "Cashfree did not return a payment session"
            }), 502

        if not payment:
            payment = Payment()
            payment.order_id = order.id
            payment.payment_id = (
                "PAY-" + uuid.uuid4().hex[:10].upper()
            )
            db.session.add(payment)

        payment.payment_method = "cashfree"
        payment.amount = order.total_amount
        payment.status = "pending"
        payment.transaction_reference = None
        payment.cashfree_order_id = cashfree_order_id
        payment.cashfree_payment_session_id = payment_session_id

        db.session.commit()

        return jsonify({
            "status": "success",
            "message": "Cashfree payment order created",
            "payment": {
                "payment_id": payment.payment_id,
                "order_id": order.id,
                "cashfree_order_id": cashfree_order_id,
                "payment_session_id": payment_session_id,
                "amount": payment.amount,
                "status": payment.status
            }
        }), 201

    except requests.RequestException:
        db.session.rollback()

        current_app.logger.exception(
            "Cashfree connection error during payment creation"
        )

        return jsonify({
            "message": "Could not connect to Cashfree"
        }), 502

    except Exception:
        db.session.rollback()

        current_app.logger.exception(
            "Unexpected error during payment creation"
        )

        return jsonify({
            "message": "Payment creation failed"
        }), 500


# VIEW PAYMENT DETAILS
@payment_bp.route("/<int:order_id>", methods=["GET"])
@jwt_required()
def get_payment_details(order_id):

    current_user_id = int(get_jwt_identity())

    order = Order.query.filter_by(
        id=order_id,
        user_id=current_user_id
    ).first()

    if not order:
        return jsonify({"message": "Order not found"}), 404

    payment = Payment.query.filter_by(
        order_id=order_id
    ).first()

    if not payment:
        return jsonify({
            "message": "Payment record not found"
        }), 404

    return jsonify({
        "status": "success",
        "payment": {
            "payment_id": payment.payment_id,
            "order_id": payment.order_id,
            "payment_method": payment.payment_method,
            "amount": payment.amount,
            "status": payment.status,
            "transaction_reference": payment.transaction_reference,
            "created_at": payment.created_at.isoformat()
        }
    }), 200


# VERIFY CASHFREE PAYMENT
@payment_bp.route("/<int:order_id>/verify", methods=["POST"])
@jwt_required()
def verify_payment(order_id):

    current_user_id = int(get_jwt_identity())

    order = Order.query.filter_by(
        id=order_id,
        user_id=current_user_id
    ).first()

    if not order:
        return jsonify({"message": "Order not found"}), 404

    payment = Payment.query.filter_by(
        order_id=order_id
    ).first()

    if not payment or not payment.cashfree_order_id:
        return jsonify({
            "message": "Cashfree payment order not found"
        }), 404

    if payment.status == "success":
        return jsonify({
            "status": "success",
            "message": "Payment is already verified"
        }), 200

    try:
        # GET CASHFREE ORDER DETAILS
        order_response = cashfree_request(
            "GET",
            f"/orders/{payment.cashfree_order_id}"
        )

        if order_response.status_code != 200:
            current_app.logger.error(
                "Cashfree order verification failed with status %s",
                order_response.status_code
            )

            return jsonify({
                "message": "Unable to verify payment order with Cashfree"
            }), 502

        cashfree_order = order_response.json()

        # GET CASHFREE PAYMENT ATTEMPTS
        payments_response = cashfree_request(
            "GET",
            f"/orders/{payment.cashfree_order_id}/payments"
        )

        if payments_response.status_code != 200:
            current_app.logger.error(
                "Cashfree payments retrieval failed with status %s",
                payments_response.status_code
            )

            return jsonify({
                "message": "Unable to retrieve Cashfree payment details"
            }), 502

        cashfree_payments = payments_response.json()


        if not isinstance(cashfree_payments, list):
            return jsonify({
                "message": "Unexpected payment response from Cashfree"
            }), 502

        # FIND SUCCESSFUL PAYMENT
        successful_payment = next(
            (
                item for item in cashfree_payments
                if item.get("payment_status") == "SUCCESS"
            ),
            None
        )

        # VERIFY PAYMENT AMOUNTS AND CURRENCY
        if successful_payment:
            cashfree_order_amount = float(
                cashfree_order.get("order_amount", 0)
            )

            cashfree_payment_amount = float(
                successful_payment.get("payment_amount", 0)
            )

            cashfree_order_currency = cashfree_order.get(
                "order_currency"
            )

            cashfree_payment_currency = successful_payment.get(
                "payment_currency"
            )

            if (
                round(cashfree_order_amount, 2) != round(float(order.total_amount), 2)
                or round(cashfree_payment_amount, 2) != round(float(payment.amount), 2)
                or cashfree_order_currency != "INR"
                or cashfree_payment_currency != "INR"
            ):
                current_app.logger.error(
                    "Cashfree amount or currency mismatch for order %s",
                    order.id
                )

                return jsonify({
                    "message": "Payment verification failed"
                }), 400

        # UPDATE DATABASE ONLY AFTER CASHFREE CONFIRMS PAYMENT
        if (
            cashfree_order.get("order_status") == "PAID"
            and successful_payment
        ):

            payment.status = "success"

            payment.transaction_reference = str(
                successful_payment.get("cf_payment_id", "")
            )

            order.payment_status = "paid"


            if order.status == "pending":
                order.status = "processing"

            db.session.commit()

            return jsonify({
                "status": "success",
                "message": "Payment verified successfully",
                "payment": {
                    "order_id": order.id,
                    "payment_status": payment.status,
                    "transaction_reference": payment.transaction_reference
                }
            }), 200

        # PAYMENT NOT YET CONFIRMED
        return jsonify({
            "status": "pending",
            "message": "Cashfree has not confirmed a successful payment yet",
            "cashfree_order_status": cashfree_order.get("order_status")
        }), 202

    except requests.RequestException:
        db.session.rollback()

        current_app.logger.exception(
            "Cashfree connection error during payment verification"
        )

        return jsonify({
            "message": "Could not connect to Cashfree for verification"
        }), 502

    except Exception:
        db.session.rollback()

        current_app.logger.exception(
            "Unexpected error during payment verification"
        )

        return jsonify({
            "message": "Payment verification failed"
        }), 500