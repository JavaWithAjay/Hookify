import os

from flask import Flask, render_template, request, jsonify, send_file
from web_app.billing.payments import create_order
import hmac
import hashlib
from web_app.billing.razorpay_client import RAZORPAY_KEY_SECRET, client
from datetime import datetime
from web_app.core.video_pipeline import VideoPipeline

# ==========================================================
# APPLICATION INITIALIZATION & HOME ROUTE
# ----------------------------------------------------------
# Purpose:
# Initialize the Flask application, create the video
# pipeline instance, and serve the homepage.
# ==========================================================

app = Flask(__name__)

pipeline = VideoPipeline()


@app.route("/")
def home():
    return render_template("index.html")

# END APPLICATION INITIALIZATION & HOME ROUTE

# ==========================================================
# VIDEO GENERATION ROUTE
# ----------------------------------------------------------
# Purpose:
# Allow video generation only for premium users who have
# completed payment verification successfully.
# ==========================================================

@app.route("/generate", methods=["POST"])
def generate():

    data = request.get_json()

    topic = data.get("topic", "").strip()
    payment_id = data.get("payment_id", "").strip()

    if not topic:
        return jsonify({
            "status": "error",
            "message": "Topic is required"
        })
    
    # Development Mode
# Premium check temporarily disabled

    # if not is_user_premium(payment_id):
    #     return jsonify({
    #         "status": "error",
    #         "message": "Premium access required. Please complete payment."
    #     })

    result = pipeline.generate_video(topic)

    return jsonify({
        "status": "success",
        "result": result
    })


# END VIDEO GENERATION ROUTE

# ==========================================================
# FEEDBACK SUBMISSION ROUTE
# ----------------------------------------------------------
# Purpose:
# Receive user feedback from the frontend and save it
# to feedback.txt along with the user's name and timestamp.
# ==========================================================

@app.route("/feedback", methods=["POST"])
def feedback():

    data = request.get_json()

    message = data.get("message", "").strip()
    name = data.get("name", "").strip()

    if not message:
        return jsonify({
            "status": "error",
            "message": "Feedback required"
        })

    with open("feedback.txt", "a", encoding="utf-8") as f:

        if not name:
            name = "Anonymous"

        f.write(
            f"\n[{datetime.now()}]\n"
            f"Name: {name}\n"
            f"Feedback: {message}\n"
        )

    return jsonify({
        "status": "success",
        "message": "Feedback saved"
    })

# END FEEDBACK SUBMISSION ROUTE

# ==========================================================
# CREATE PAYMENT ROUTE
# ----------------------------------------------------------
# Purpose:
# Create a new Razorpay order and open the payment page.
# The amount is received from the request and an order is
# generated before rendering the payment template.
# ==========================================================

@app.route("/create-payment")
def create_payment():
    amount = int(request.args.get("amount", 10))

    order = create_order(amount)

    return render_template(
        "payment.html",
        order_id=order["id"],
        amount=amount
    )

# END CREATE PAYMENT ROUTE

# ==========================================================
# PAYMENT VERIFICATION ROUTE
# ----------------------------------------------------------
# Purpose:
# Verify Razorpay payment signature after successful payment.
# If verification succeeds, save payment details and mark
# the payment as SUCCESS.
# ==========================================================

@app.route("/verify-payment", methods=["POST"])
def verify_payment():

    data = request.get_json()

    payment_id = data.get("razorpay_payment_id")
    order_id = data.get("razorpay_order_id")
    signature = data.get("razorpay_signature")

    if not payment_id or not order_id or not signature:
        return jsonify({
            "status": "error",
            "message": "Missing payment details"
        })

    try:
        generated_signature = hmac.new(
            bytes(RAZORPAY_KEY_SECRET, 'utf-8'),
            bytes(order_id + "|" + payment_id, 'utf-8'),
            hashlib.sha256
        ).hexdigest()

        if generated_signature == signature:

            with open("payments.txt", "a") as f:
                f.write(f"{payment_id},{order_id},SUCCESS\n")

            return jsonify({
                "status": "success",
                "message": "Payment verified"
            })

        else:
            return jsonify({
                "status": "error",
                "message": "Invalid signature"
            })

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        })
    
# END PAYMENT VERIFICATION ROUTE

# ==========================================================
# PREMIUM USER VERIFICATION FUNCTION
# ----------------------------------------------------------
# Purpose:
# Verify whether a payment_id exists in payments.txt.
# ==========================================================

def is_user_premium(payment_id):

    if not payment_id:
        return False

    try:

        with open("payments.txt", "r") as f:

            for line in f:

                saved_payment_id = line.split(",")[0]

                if saved_payment_id == payment_id:
                    return True

        return False

    except FileNotFoundError:
        return False

# END PREMIUM USER VERIFICATION FUNCTION


# ==========================================================
# APPLICATION STARTING POINT
# ----------------------------------------------------------
# Runs the Flask application when this file is executed
# directly.
# ==========================================================

# ==========================================================
# DOCX DOWNLOAD ROUTE
# ==========================================================

from docx import Document

@app.route("/download-docx", methods=["POST"])
def download_docx():

    data = request.get_json()

    script = data.get("script", "")

    doc = Document()

    doc.add_heading(
        "Hookify Generated Script",
        level=1
    )

    doc.add_paragraph(script)

    file_name = "hookify-script.docx"

    file_path = os.path.abspath(file_name)

    doc.save(file_path)

    return send_file(
        file_path,
        as_attachment=True,
        download_name="hookify-script.docx"
    )

# ==========================================================
# END DOCX DOWNLOAD ROUTE
# ==========================================================

if __name__ == "__main__":
    app.run(debug=True)

# ==========================================================
# END OF FILE
# ==========================================================