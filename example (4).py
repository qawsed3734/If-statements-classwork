hour = int(input("Enter the hour (0-23): "))

if hour < 0 or hour > 24:
    print("Invalid input. Please enter an hour between 0 and 23.")
elif 0 <= hour <= 5:
        print("It's Night.")
elif 6 <= hour <= 11:
        print("It's Morning.")
elif 12 <= hour <= 17:
        print("It's Afternoon.")
elif 18 <= hour <= 20:
        print("It's Evening.")
else:
        print("It's Night.")
        
        number = int(input("Enter a number: "))
:
