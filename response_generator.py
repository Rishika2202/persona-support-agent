def generate_response(persona, kb_content):

    if persona == "Technical Expert":
        return f"""
Technical Analysis:

{kb_content}

Additional Recommendation:
Please review logs, configurations and diagnostic reports.
"""

    elif persona == "Frustrated User":
        return f"""
I understand this situation is frustrating.

{kb_content}

We appreciate your patience and will help resolve this issue as quickly as possible.
"""

    elif persona == "Business Executive":
        return f"""
Executive Summary:

{kb_content}

Recommended Action:
Address this issue promptly to minimize operational and business impact.
"""

    else:
        return f"""
Support Response:

{kb_content}
"""