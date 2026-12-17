
import datetime

print("JARVIS AI STARTED!")
print("Jarvis: Hello Boss! Ami tomar Jarvis.")

while True:
    user = input("Boss: ").lower().strip()

        if user in ["exit", "bye", "bondho"]:
                print("Jarvis: Bye Boss!")
                        break

                         4   elif "hello" in user or "hi" in user:
                                    print("Jarvis: Hello Boss! Kemon acho?")

                                        elif "name" in user or "naam" in user:
                                                print("Jarvis: Amar naam Jarvis AI.")

                                                    elif "time" in user or "somoy" in user:
                                                            now = datetime.datetime.now()
                                                                    print("Jarvis:", now.strftime("%I:%M %p"))

                                                                        elif "friend" in user:
                                                                                print("Jarvis: Of course Boss! Ami tomar friend.")

                                                                                    elif "who are you" in user:
                                                                                            print("Jarvis: I am your personal assistant.")

                                                                                                elif "how are you" in user:
                                                                                                        print("Jarvis: I am fine Boss!")

                                                                                                            else:
                                                                                                                    print("Jarvis: Bujhte parchi Boss. Aro bolo!")
                
        print