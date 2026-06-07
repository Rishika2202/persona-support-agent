from persona_detector import detect_persona
from knowledge_base import retrieve_kb
from response_generator import generate_response
from escalation import needs_escalation, handoff_context


def main():

    print("\n=== Persona-Adaptive Customer Support Agent ===")
    print("Type 'exit' anytime to quit.\n")

    while True:

        query = input("Customer Query: ")

        if query.lower() in ["exit", "quit", "bye"]:
            print("\nThank you for using the Customer Support Agent!")
            break

        persona = detect_persona(query)

        kb_content = retrieve_kb(query)

        response = generate_response(persona, kb_content)

        print("\n-----------------------------------")
        print(f"Detected Persona: {persona}")
        print("-----------------------------------")

        print(response)

        if needs_escalation(query):

            print("\n⚠ ESCALATION REQUIRED")

            context = handoff_context(persona, query)

            print("\nContext Handoff:")
            for key, value in context.items():
                print(f"{key}: {value}")

        print("\n")


if __name__ == "__main__":
    main()