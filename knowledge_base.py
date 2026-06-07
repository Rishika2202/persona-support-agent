knowledge_base = {
    "login": "Please reset your password using the Forgot Password option.",
    "password": "Please reset your password using the Forgot Password option.",
    "account": "Verify account information and security settings.",

    "api": "Verify API credentials and endpoint configuration.",
    "integration": "Verify API credentials and endpoint configuration.",
    "server": "Please check server availability and logs.",
    "error": "Review the error logs and retry the operation.",
    "database": "Verify database connectivity and configuration settings.",
    "backend": "Check backend service status and logs.",

    "payment": "Check payment details and available balance.",
    "refund": "Refund requests are reviewed within 3 to 5 business days.",

    "not working": "Please try clearing your cache and retrying the operation.",
    "issue": "Our support team is investigating the reported issue.",
    "problem": "Please provide additional details so we can troubleshoot.",
    "slow": "Check your network connection and system performance.",
    "crash": "Please restart the application and review the error logs.",

    "revenue": "This issue may impact business operations and requires prompt attention.",
    "client": "Our team is investigating customer-impacting issues.",
    "clients": "Our team is investigating customer-impacting issues.",
    "business": "This issue has potential business impact and is under review.",
    "cost": "The issue is being reviewed to minimize operational costs.",

    "urgent": "This request has been marked as high priority.",
    "critical": "This issue has been flagged for immediate review.",
    "manager": "A senior support representative will review this request.",
    "legal": "This case requires review by the appropriate support team.",

    "annoyed": "We understand your frustration and are reviewing the issue.",
    "frustrated": "Our support team is investigating this problem.",
    "worst": "We apologize for the inconvenience caused.",
    "experience": "Customer experience is important to us and we are working on a resolution."
}


def retrieve_kb(query):
    query = query.lower()

    matches = []

    for keyword, solution in knowledge_base.items():
        if keyword in query:
            matches.append(solution)

    if matches:
        return "\n".join(dict.fromkeys(matches))

    return "No relevant knowledge base article found."