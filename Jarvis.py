
import datetime
import random

def jarvis():
    print("=" * 35)
    print("       JARVIS AI ASSISTANT")
    print("          SYSTEM ONLINE")
    print("=" * 35)

    name = "Boss"

    while True:
        command = input("\nBoss: ").lower().strip()

        if command in ["exit", "bye", "stop"]:
            print("Jarvis: Goodbye Boss!")
            break

        elif "hello" in command or "hi" in command:
            print("Jarvis: Hello Boss! How can I help you?")

        elif "time" in command:
            now = datetime.datetime.now()
            print("Jarvis: Current time is", now.strftime("%I:%M %p"))

        elif "date" in command:
            print("Jarvis: Today is", datetime.date.today())

        elif "your name" in command:
            print("Jarvis: I am your personal assistant Jarvis.")

        elif "how are you" in command:
            print("Jarvis: I am always ready to help you, Boss!")

        elif "joke" in command:
            jokes = [
                "Why did the computer go to sleep? It was tired!",
                "I told my computer a joke. It crashed laughing!"
            ]
            print("Jarvis:", random.choice(jokes))

        elif "help" in command:
            print("Jarvis: I can tell time, date, jokes and chat.")

        else:
            print("Jarvis: Sorry Boss, I don't understand yet.")

if __name__ == "__main__":
    jarvis()
