print("Hello! I am AI bot. Please enter your name.")

name = input()

print("Nice to meet you,", name, "!")

print("How are you feeling today? (good/bad) : ")
mood = input().lower()

if mood == "good":
    print("I'm glad to hear that!")
elif mood == "bad":
    print("I'm sorry to hear that. Hope things get better soon.")
else:
    print("I see. Sometimes it's hsrd to put feelings into words")
    
print(f"It was nice chatting with you", name,". Goodbye!")