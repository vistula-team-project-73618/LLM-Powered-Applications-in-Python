
import os
from openai import OpenAI, OpenAIError

MAX_INPUT_LENGTH = 2000
MAX_HISTORY = 10

MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")

SYSTEM_PROMPT = (
    "You are a friendly study assistant. "
    "Explain technical concepts using simple language "
    "and practical examples. If you are unsure, say so."
)


def main():
    if not os.getenv("OPENAI_API_KEY"):
        print("Error: OPENAI_API_KEY is not configured.")
        return

    client = OpenAI()
    messages = []

    print("================================")
    print("      Python Study Chatbot")
    print("================================")
    print("Type 'quit' to exit.\n")

    while True:
        try:
            question = input("You: ").strip()

            if question.lower() == "quit":
                print("Goodbye!")
                break

            if not question:
                print("Please enter a question.")
                continue

            if len(question) > MAX_INPUT_LENGTH:
                print("Your question is too long.")
                continue

            request_messages = messages + [
                {"role": "user", "content": question}
            ]

            response = client.responses.create(
                model=MODEL,
                instructions=SYSTEM_PROMPT,
                input=request_messages,
                max_output_tokens=500
            )

            answer = response.output_text

            print(f"\nAssistant: {answer}\n")

            messages = request_messages + [
                {"role": "assistant", "content": answer}
            ]

            messages = messages[-MAX_HISTORY:]

        except OpenAIError:
            print("API request failed. Check your configuration.")

        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()
