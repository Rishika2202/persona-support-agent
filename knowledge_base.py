knowledge_base = {
    "login": "Please reset your password using the Forgot Password option.",
    "password": "Please reset your password using the Forgot Password option.",

    "api": "Verify API credentials and endpoint configuration.",
    "integration": "Verify API credentials and endpoint configuration.",

    "payment": "Check payment details and available balance.",
    "refund": "Refund requests are reviewed within 3-5 business days.",

    "server": "Please check server availability and logs.",
    "error": "Review the error logs and retry the operation.",

    "account": "Verify account information and security settings."
}


def retrieve_kb(query):
    query = query.lower()

    for keyword, solution in knowledge_base.items():
        if keyword in query:
            return solution

    return "No relevant knowledge base article found."