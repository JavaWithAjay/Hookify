# ==========================================================
# RAZORPAY ORDER CREATION MODULE
# ----------------------------------------------------------
# Purpose:
# Create a new Razorpay order for the specified amount
# and return the generated order details.
# ==========================================================

from web_app.billing.razorpay_client import client

def create_order(amount):
    return client.order.create({
        "amount": amount * 100,
        "currency": "INR",
        "payment_capture": 1
    })

# ==========================================================
# END RAZORPAY ORDER CREATION MODULE
