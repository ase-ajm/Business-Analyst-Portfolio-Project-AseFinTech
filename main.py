# subprocess lets us run each feature as a separate Python script
import subprocess


# Display the main menu
print("===== New Hire Probation Data =====")

print("1. View Average Training Score")
print("2. View Average Onboarding Completion")
print("3. View Average Manager Check-Ins")
print("4. View Average IT Setup Delay Days")
print("5. View Average First Time to Task")
print("6. View Probation Outcome")
print("7. Exit")

choice = input("Enter choice: ")

# Run the matching script based on user input
if choice == "1":
    subprocess.run(["python", "scripts/avgTraining.py"])
elif choice == "2":
    subprocess.run(["python", "scripts/avgOnboarding.py"])
elif choice == "3":
    subprocess.run(["python", "scripts/avgManager.py"])
elif choice == "4":
    subprocess.run(["python", "scripts/avgSetup.py"])
elif choice == "5":
    subprocess.run(["python", "scripts/avgTask.py"])
elif choice == "6":
    subprocess.run(["python", "scripts/probation.py"])
elif choice == "7":
    print("Exit!")
else:
    print("Try again.")
