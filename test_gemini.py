
from gemini_agent import ask_gemini


print("===== VOICEOPS SAATHI AI =====")

while True:

    question = input("\nYou: ")

    if question.lower() == "exit":
        print("Goodbye!")
        break

    answer = ask_gemini(question)

    print("\nVoiceOps Saathi:", answer)
