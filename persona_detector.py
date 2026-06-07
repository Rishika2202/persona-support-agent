def detect_persona(query):
    query = query.lower()

    technical_keywords = [
        "api", "database", "server", "integration",
        "backend", "configuration", "error", "bug",
        "code", "system", "technical"
    ]

    frustrated_keywords = [
        "frustrated", "angry", "annoyed",
        "terrible", "worst", "upset",
        "not working", "fed up", "disappointed"
    ]

    executive_keywords = [
        "business", "revenue", "client",
        "customer impact", "cost",
        "deadline", "stakeholder", "profit"
    ]

    scores = {
        "Technical Expert": 0,
        "Frustrated User": 0,
        "Business Executive": 0
    }

    for word in technical_keywords:
        if word in query:
            scores["Technical Expert"] += 1

    for word in frustrated_keywords:
        if word in query:
            scores["Frustrated User"] += 1

    for word in executive_keywords:
        if word in query:
            scores["Business Executive"] += 1

    highest = max(scores.values())

    if highest == 0:
        return "General User"

    return max(scores, key=scores.get)