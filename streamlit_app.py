import streamlit as st
from openai import OpenAI

from app.privacy import mask_pii
from app.human_review import get_review_status
from app.audit_logger import log_event

st.title("AI Governance Chatbot")

st.write(
    "Customer support AI assistant with privacy protection, "
    "human oversight and audit logging."
)

st.warning(
    "AI-generated responses may contain errors. "
    "Important decisions require human review."
)

demo_mode = st.checkbox("Demo mode (no API key required)", value=True)

openai_api_key = ""

if not demo_mode:
    openai_api_key = st.text_input(
        "OpenAI API Key", type="password"
    )

if "messages" not in st.session_state:
    st.session_state.messages = []

if "model_history" not in st.session_state:
    st.session_state.model_history = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Enter your message"):

    log_event("USER_REQUEST_RECEIVED")

    # PII Protection
    safe_prompt = mask_pii(prompt)

    if safe_prompt != prompt:
        log_event("PII_MASKED")
        log_event("GOVERNANCE_CONTROL_TRIGGERED")
        st.info("Personal information has been masked.")

    st.session_state.messages.append(
        {"role": "user", "content": safe_prompt}
    )

    with st.chat_message("user"):
        st.markdown(safe_prompt)

    # Human Oversight
    status = get_review_status(safe_prompt)

    if status == "PENDING_REVIEW":

        log_event("HUMAN_REVIEW_REQUESTED")
        log_event("GOVERNANCE_CONTROL_TRIGGERED")

        response = (
            "PENDING_REVIEW: "
            "This request requires human review."
        )

    elif demo_mode:

        response = (
            "DEMO MODE: Request passed governance checks. "
            "No AI model was contacted."
        )

    elif not openai_api_key:

        response = "Please enter your OpenAI API key."

    else:

        # Generate AI response
        client = OpenAI(api_key=openai_api_key)

        messages = st.session_state.model_history + [
            {"role": "user", "content": safe_prompt}
        ]

        try:
            result = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=messages
            )

            response = mask_pii(
                result.choices[0].message.content or ""
            )

            st.session_state.model_history = messages + [
                {"role": "assistant", "content": response}
            ]

            log_event("AI_RESPONSE_GENERATED")

        except Exception:
            response = "Unable to generate an AI response."

    with st.chat_message("assistant"):
        st.markdown(response)

    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )
