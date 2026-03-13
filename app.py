from classifier import classify_intent
from router import route_and_respond
from logger import log_route


def main():

    print("Prompt Router AI")
    print("Type 'exit' to quit\n")

    while True:

        message = input("User: ")

        if message.lower() == "exit":
            break

        intent_data = classify_intent(message)

        response = route_and_respond(message, intent_data)

        print("\nAssistant:", response, "\n")

        log_route(
            intent_data["intent"],
            intent_data["confidence"],
            message,
            response
        )


if __name__ == "__main__":
    main()