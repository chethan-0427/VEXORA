from flask import Blueprint, request, jsonify, current_app
from extensions import db
from models import User
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from itsdangerous import URLSafeTimedSerializer, BadSignature, SignatureExpired
from email.message import EmailMessage
import smtplib
import os
import re

auth_bp = Blueprint("auth", __name__)


# EMAIL VALIDATION
def is_valid_email(email):
    return bool(
        re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email)
    )


# PASSWORD RESET TOKEN GENERATOR
def generate_reset_token(user):
    serializer = URLSafeTimedSerializer(
        current_app.config["SECRET_KEY"]
    )

    return serializer.dumps(
        {
            "user_id": user.id,
            "password_hash": user.password_hash
        },
        salt="password-reset"
    )


# SEND PASSWORD RESET EMAIL
def send_reset_email(user, token):

    smtp_host = os.getenv("SMTP_HOST")
    smtp_port = int(os.getenv("SMTP_PORT", "587"))
    smtp_email = os.getenv("SMTP_EMAIL")
    smtp_password = os.getenv("SMTP_PASSWORD")
    frontend_url = os.getenv(
        "FRONTEND_URL",
        "http://localhost:5173"
    )

    if not all([smtp_host, smtp_email, smtp_password]):
        current_app.logger.warning(
            "Email settings are not configured."
        )
        return

    reset_link = (
        f"{frontend_url}/reset-password.html?token={token}"
    )

    message = EmailMessage()
    message["Subject"] = "VEXORA - Password Reset"
    message["From"] = smtp_email
    message["To"] = user.email

    message.set_content(
        f"""
Hello {user.full_name},

We received a request to reset your VEXORA account password.

Use the link below to reset your password:

{reset_link}

This link expires in 30 minutes.

If you did not request this, you can ignore this email.

VEXORA Team
"""
    )

    with smtplib.SMTP(smtp_host, smtp_port) as server:
        server.starttls()
        server.login(smtp_email, smtp_password)
        server.send_message(message)


# USER REGISTRATION
@auth_bp.route("/register", methods=["POST"])
def register():

    data = request.get_json()

    if not isinstance(data, dict):
        return jsonify({"message": "Invalid request"}), 400

    full_name = str(data.get("full_name") or "").strip()
    email = str(data.get("email") or "").strip().lower()
    password = data.get("password", "")
    phone = str(data.get("phone") or "").strip()

    if not full_name or not email or not password or not phone:
        return jsonify({
            "message": "Name, email, phone and password are required"
        }), 400

    if not re.fullmatch(r"\d{10}", phone):
        return jsonify({
            "message": "Please enter a valid 10-digit phone number"
        }), 400

    if not is_valid_email(email):
        return jsonify({
            "message": "Please enter a valid email address"
        }), 400

    if not isinstance(password, str) or len(password) < 8:
        return jsonify({
            "message": "Password must contain at least 8 characters"
        }), 400

    existing_user = User.query.filter_by(email=email).first()

    if existing_user:
        return jsonify({
            "message": "Email already registered"
        }), 409

    existing_phone = User.query.filter_by(phone=phone).first()

    if existing_phone:
        return jsonify({
            "message": "Phone number already registered"
        }), 409

    new_user = User()
    new_user.full_name = full_name
    new_user.email = email
    new_user.phone = phone
    new_user.set_password(password)

    db.session.add(new_user)
    db.session.commit()

    return jsonify({
        "status": "success",
        "message": "Registration successful!",
        "user": {
            "id": new_user.id,
            "full_name": new_user.full_name,
            "email": new_user.email,
            "role": new_user.role
        }
    }), 201


# USER LOGIN
@auth_bp.route("/login", methods=["POST"])
def login():

    data = request.get_json()

    if not isinstance(data, dict):
        return jsonify({"message": "Invalid request"}), 400

    identifier = str(data.get("identifier") or "").strip().lower()
    password = data.get("password", "")

    if not identifier or not isinstance(password, str) or not password:
        return jsonify({
            "message": "Email/phone and password are required"
        }), 400

    user = User.query.filter(
        (User.email == identifier) | (User.phone == identifier)
    ).first()

    if not user or not user.check_password(password):
        return jsonify({
            "message": "Invalid email/phone or password"
        }), 401

    access_token = create_access_token(
        identity=str(user.id)
    )

    return jsonify({
        "status": "success",
        "message": "Login successful!",
        "access_token": access_token,
        "user": {
            "id": user.id,
            "full_name": user.full_name,
            "email": user.email,
            "role": user.role
        }
    }), 200


# FORGOT PASSWORD
@auth_bp.route("/forgot-password", methods=["POST"])
def forgot_password():

    data = request.get_json()

    if not isinstance(data, dict):
        return jsonify({"message": "Invalid request"}), 400

    email = str(data.get("email") or "").strip().lower()

    if not email:
        return jsonify({
            "message": "Email is required"
        }), 400

    user = User.query.filter_by(email=email).first()

    if user:
        try:
            token = generate_reset_token(user)
            send_reset_email(user, token)

        except Exception:
            current_app.logger.exception(
                "Password reset email could not be sent."
            )

    return jsonify({
        "status": "success",
        "message": "If the email is registered, password reset instructions will be sent."
    }), 200


# RESET PASSWORD
@auth_bp.route("/reset-password", methods=["POST"])
def reset_password():

    data = request.get_json()

    if not isinstance(data, dict):
        return jsonify({"message": "Invalid request"}), 400

    token = data.get("token")
    new_password = data.get("new_password")

    if not token or not new_password:
        return jsonify({
            "message": "Reset token and new password are required"
        }), 400

    if not isinstance(new_password, str) or len(new_password) < 8:
        return jsonify({
            "message": "Password must contain at least 8 characters"
        }), 400

    serializer = URLSafeTimedSerializer(
        current_app.config["SECRET_KEY"]
    )

    try:
        token_data = serializer.loads(
            token,
            salt="password-reset",
            max_age=1800
        )

    except SignatureExpired:
        return jsonify({
            "message": "Password reset link has expired"
        }), 400

    except BadSignature:
        return jsonify({
            "message": "Invalid password reset link"
        }), 400

    user = db.session.get(User, token_data.get("user_id"))

    if not user:
        return jsonify({
            "message": "User not found"
        }), 404

    # Check whether the token has already been used
    if user.password_hash != token_data.get("password_hash"):
        return jsonify({
            "message": "This password reset link is invalid or has already been used"
        }), 400

    user.set_password(new_password)
    db.session.commit()

    return jsonify({
        "status": "success",
        "message": "Password reset successfully. Please log in with your new password."
    }), 200


# USER PROFILE
@auth_bp.route("/profile", methods=["GET"])
@jwt_required()
def profile():

    current_user_id = get_jwt_identity()
    user = db.session.get(User, int(current_user_id))

    if not user:
        return jsonify({
            "message": "User not found"
        }), 404

    return jsonify({
        "status": "success",
        "user": {
            "id": user.id,
            "full_name": user.full_name,
            "email": user.email,
            "phone": user.phone,
            "role": user.role
        }
    }), 200


# UPDATE USER PROFILE
@auth_bp.route("/profile", methods=["PUT"])
@jwt_required()
def update_profile():

    current_user_id = get_jwt_identity()
    user = db.session.get(User, int(current_user_id))

    if not user:
        return jsonify({
            "message": "User not found"
        }), 404

    data = request.get_json()

    if not isinstance(data, dict):
        return jsonify({
            "message": "Invalid request"
        }), 400

    if "full_name" in data:
        full_name = str(data["full_name"]).strip()

        if not full_name:
            return jsonify({
                "message": "Name cannot be empty"
            }), 400

        user.full_name = full_name

    if "phone" in data:
        phone = str(data["phone"]).strip()

        if not re.fullmatch(r"\d{10}", phone):
            return jsonify({
                "message": "Please enter a valid 10-digit phone number"
            }), 400

        existing_phone = User.query.filter(
            User.phone == phone,
            User.id != user.id
        ).first()

        if existing_phone:
            return jsonify({
                "message": "Phone number already registered"
            }), 409

        user.phone = phone

    db.session.commit()

    return jsonify({
        "status": "success",
        "message": "Profile updated successfully!",
        "user": {
            "id": user.id,
            "full_name": user.full_name,
            "email": user.email,
            "phone": user.phone,
            "role": user.role
        }
    }), 200
