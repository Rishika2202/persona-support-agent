def needs_escalation(query):

    escalation_keywords = [
        "urgent",
        "critical",
        "legal",
        "lawsuit",
        "escalate",
        "manager",
        "refund"
    ]

    query = query.lower()

    return any(word in query for word in escalation_keywords)


def handoff_context(persona, query):

    return {
        "Persona": persona,
        "Customer_Query": query,
        "Priority": "High",
        "Status": "Escalated to Human Agent"
    }