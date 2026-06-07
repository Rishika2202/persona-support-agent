import streamlit as st

from persona_detector import detect_persona
from knowledge_base import retrieve_kb
from response_generator import generate_response
from escalation import needs_escalation, handoff_context


st.set_page_config(
    page_title="Persona Adaptive Support Agent",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Persona-Adaptive Customer Support Agent")

st.markdown("""
This AI agent:
- Detects customer persona
- Retrieves knowledge base content
- Adapts response tone
- Escalates critical cases
""")

query = st.text_area(
    "Enter Customer Query",
    placeholder="Example: My API integration is failing and affecting revenue..."
)

if st.button("Generate Response"):

    if query:

        persona = detect_persona(query)

        kb_content = retrieve_kb(query)

        response = generate_response(persona, kb_content)

        st.subheader("Detected Persona")
        st.success(persona)

        st.subheader("Knowledge Base Result")
        st.info(kb_content)

        st.subheader("Generated Response")
        st.write(response)

        if needs_escalation(query):

            st.error("⚠ Escalation Required")

            context = handoff_context(persona, query)

            st.subheader("Context Handoff")

            st.json(context)

    else:
        st.warning("Please enter a customer query.")