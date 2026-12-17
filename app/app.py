
import streamlit as st
import requests

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Customer Support Portal",
    page_icon="💬",
    layout="centered"
)

# n8n Webhook URL
WEBHOOK_URL = "http://localhost:5678/webhook/customer-complaint"


# ==========================================
# 2. CUSTOM CSS
# ==========================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #F3F6FC;
}

/* Main content */
.block-container {
    max-width: 750px;
    padding-top: 3rem;
}

/* Headings */
h1, h2, h3 {
    color: #172554 !important;
}

/* General text */
p, label {
    color: #334155 !important;
}

/* Form card */
div[data-testid="stForm"] {
    background-color: #FFFFFF !important;
    padding: 30px;
    border-radius: 16px;
    border: 1px solid #DCE3F0;
    box-shadow: 0 8px 25px rgba(30, 41, 59, 0.07);
}

/* Text inputs */
.stTextInput input,
.stTextArea textarea {
    background-color: #FFFFFF !important;
    color: #1E293B !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 8px !important;
}

/* Input placeholders */
.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #94A3B8 !important;
    opacity: 1 !important;
}

/* Dropdown */
.stSelectbox div[data-baseweb="select"] {
    background-color: #FFFFFF !important;
}

/* Submit button */
.stFormSubmitButton button {
    background-color: #4338CA !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 8px;
    font-weight: 600;
    padding: 10px 24px;
}

/* Button text */
.stFormSubmitButton button p,
.stFormSubmitButton button span {
    color: #FFFFFF !important;
}

/* Button hover */
.stFormSubmitButton button:hover {
    background-color: #312E81 !important;
}

/* Divider */
hr {
    border-color: #CBD5E1 !important;
}


/* Success and information message text */
div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span,
div[data-testid="stAlert"] div {
    color: #FFFFFF !important;
}

/* Success message */
div[data-testid="stAlert"]:has(svg[data-testid="stAlertIcon"]) {
    border-radius: 10px;
}

/* Make alert text readable */
div[data-testid="stAlert"] {
    font-weight: 500 !important;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. HEADER
# ==========================================

st.title("How can we help you?")
st.subheader("We're here to make things right.")

st.write(
    "We value your feedback. Tell us about your experience "
    "and our support team will look into it."
)

st.divider()


# ==========================================
# 4. CUSTOMER COMPLAINT FORM
# ==========================================

with st.form("complaint_form"):

    st.subheader("Submit a Support Request")

    customer_name = st.text_input(
        "Full Name",
        placeholder="Enter your full name"
    )

    email = st.text_input(
        "Email Address",
        placeholder="Enter your email address"
    )

    complaint_type = st.selectbox(
        "What is your issue related to?",
        [
            "Select a category",
            "Order & Delivery",
            "Product or Service Quality",
            "Payment & Billing",
            "Return & Refund",
            "Account Issues",
            "Technical Issues",
            "Customer Service",
            "Other"
        ]
    )

    reference_id = st.text_input(
        "Order ID / Booking ID / Transaction ID (Optional)",
        placeholder="Enter your reference ID if available"
    )

    complaint = st.text_area(
        "Describe your issue",
        placeholder="Please explain your problem in as much detail as possible...",
        height=180
    )

    submitted = st.form_submit_button(
        "Submit Complaint",
        use_container_width=True
    )


# ==========================================
# 5. FORM VALIDATION & WEBHOOK INTEGRATION
# ==========================================

if submitted:

    if not customer_name.strip() or not email.strip() or not complaint.strip():
        st.error("Please fill in all required fields.")

    elif "@" not in email or "." not in email:
        st.error("Please enter a valid email address.")

    elif complaint_type == "Select a category":
        st.error("Please select a complaint category.")

    else:

        # Prepare complaint data
        complaint_data = {
            "customer_name": customer_name.strip(),
            "email": email.strip(),
            "complaint": complaint.strip(),
            "complaint_type": complaint_type,
            "reference_id": reference_id.strip(),
            "source": "Streamlit Web Form"
        }

        try:

            # Send POST request to n8n
            response = requests.post(
                WEBHOOK_URL,
                json=complaint_data,
                timeout=20
            )

            if response.ok:

                st.success(
                    "Your complaint has been submitted successfully!"
                )

                st.info(
                    "Our support team will review your complaint. "
                    "Thank you for contacting us."
                )

            else:

                st.error(
                    f"Submission failed. Server returned "
                    f"status code: {response.status_code}"
                )

        except requests.exceptions.RequestException as error:

            st.error(
                "Unable to connect to our support system. "
                "Please try again later."
            )

            st.caption(f"Technical details: {error}")


# ==========================================
# 6. FOOTER
# ==========================================

st.divider()

st.markdown("""
<div style="
    text-align: center;
    color: #334155;
    font-size: 15px;
    line-height: 1.8;
    padding: 15px;
">
    <b style="color: #172554;">Your experience matters to us.</b>
    <br>
    Thank you for helping us improve.
</div>
""", unsafe_allow_html=True)