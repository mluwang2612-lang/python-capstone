
import pandas as pd
import matplotlib.pyplot as plt

# Sample study sessions
data = [
    [1, "Python", 45],
    [1, "Maths", 30],
    [2, "Python", 60],
    [2, "English", 40],
    [3, "Maths", 50],
    [3, "Python", 35],
    [4, "English", 45],
    [5, "Maths", 60],
    [6, "Python", 50],
    [7, "English", 30]
]

df = pd.DataFrame(data, columns=["Day", "Subject", "Minutes"])

while True:
    print("\n===== STUDY TIME TRACKER =====")
    print("1. Add Study Session")
    print("2. View Saved Sessions")
    print("3. Show Summary")
    print("4. Display Charts")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        day = int(input("Enter day (1-7): "))

        if day < 1 or day > 7:
            print("Invalid day!")
            continue

        subject = input("Enter subject: ")
        minutes = int(input("Enter minutes studied: "))

        if subject.strip() == "" or minutes <= 0:
            print("Invalid subject or study time!")
            continue

        new_session = pd.DataFrame(
            [[day, subject, minutes]],
            columns=["Day", "Subject", "Minutes"]
        )

        df = pd.concat([df, new_session], ignore_index=True)
        print("Study session added successfully!")

    elif choice == "2":
        print("\nSaved Study Sessions:")
        print(df.to_string(index=False))

    elif choice == "3":
        print("\n===== STUDY SUMMARY =====")

        print("Total study time:",
              df["Minutes"].sum(), "minutes")

        print("\nTotal time per subject:")
        print(df.groupby("Subject")["Minutes"].sum())

        print("\nTotal time per day:")
        print(df.groupby("Day")["Minutes"].sum())

    elif choice == "4":
        # Bar chart by subject
        df.groupby("Subject")["Minutes"].sum().plot(
            kind="bar", title="Study Time by Subject"
        )
        plt.xlabel("Subject")
        plt.ylabel("Minutes")
        plt.tight_layout()
        plt.show()

        # Line chart by day
        df.groupby("Day")["Minutes"].sum().plot(
            kind="line", marker="o", title="Daily Study Time"
        )
        plt.xlabel("Day (1 = Monday)")
        plt.ylabel("Minutes")
        plt.xticks(range(1, 8))
        plt.grid()
        plt.tight_layout()
        plt.show()

    elif choice == "5":
        print("Thank you for using Study Time Tracker!")
        break

    else:
        print("Invalid choice! Please try again.")
