# Simple Reflex Agent - Vacuum Cleaner

location = input("Enter location (A/B): ")
status = input("Enter status (Clean/Dirty): ")

if status == "Dirty":
    print("Action: Suck")
    print("Room is now Clean")

elif location == "A":
    print("Action: Move Right")

else:
    print("Action: Move Left")

print("Vacuum Cleaner Agent Completed")