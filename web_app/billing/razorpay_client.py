# ==========================================================
# RAZORPAY CLIENT CONFIGURATION
# ----------------------------------------------------------
# Purpose:
# Configure Razorpay credentials and initialize the
# Razorpay client for payment processing.
# ==========================================================

import razorpay

RAZORPAY_KEY_ID = "rzp_live_SvxhvVFBftgK3u"
RAZORPAY_KEY_SECRET = "d2dhNw0OwUIWmhuSBp6G4blt"

client = razorpay.Client(auth=(RAZORPAY_KEY_ID, RAZORPAY_KEY_SECRET))

# ==========================================================
# END RAZORPAY CLIENT CONFIGURATION
