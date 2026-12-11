
from flask import Flask, jsonify, request
from flask_cors import CORS
from werkzeug.security import generate_password_hash
from mysql.connector import IntegrityError
from db import get_db_connection

app = Flask(__name__)
CORS(app)


@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to SmartCharge AI Backend!",
        "status": "Backend is running successfully"
    })


@app.route("/test-db")
def test_db():
    try:
        connection = get_db_connection()

        if connection.is_connected():
            connection.close()
            return jsonify({
                "message": "MySQL connected successfully!"
            })

    except Exception:
        return jsonify({
            "error": "Database connection failed"
        }), 500


@app.route("/register", methods=["POST"])
def register():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Invalid request"}), 400

    full_name = data.get("full_name", "").strip()
    email = data.get("email", "").strip().lower()
    phone = data.get("phone", "").strip()
    password = data.get("password", "")
    account_type = data.get("account_type", "")

    if not all([full_name, email, password, account_type]):
        return jsonify({
            "error": "Please fill in all required fields"
        }), 400

    if account_type not in ["EV User", "Homeowner"]:
        return jsonify({
            "error": "Invalid account type"
        }), 400

    if len(password) < 8:
        return jsonify({
            "error": "Password must contain at least 8 characters"
        }), 400

    hashed_password = generate_password_hash(password)

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        query = """
            INSERT INTO users
            (full_name, email, phone, password, account_type)
            VALUES (%s, %s, %s, %s, %s)
        """

        values = (
            full_name,
            email,
            phone,
            hashed_password,
            account_type
        )

        cursor.execute(query, values)
        connection.commit()

        return jsonify({
            "message": "Registration successful!"
        }), 201

    except IntegrityError:
        return jsonify({
            "error": "This email is already registered"
        }), 409

    except Exception:
        if connection:
            connection.rollback()

        return jsonify({
            "error": "Registration failed. Please try again."
        }), 500

    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()


if __name__ == "__main__":
    app.run(debug=True)
