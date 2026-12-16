
print("================================")
print("       JARVIS AI ONLINE")
print("================================")

print("Hello! Ami tomar JARVIS AI.")

while True:
    command = input("\nboss: ").lower()

    if command in ["bye", "exit", "bondho"]:
        print("JARVIS: Abar kotha hobe!")
        break

    elif "hello" in command:
        print("JARVIS: Hello! Kemon acho?")

    elif "name" in command:
        print("JARVIS: Amar naam JARVIS.")

    elif "time" in command:
        from datetime import datetime
        print("JARVIS:", datetime.now().strftime("%I:%M %p"))

    else:
        print("JARVIS: Bujhte parchi. Aro bolo!")
