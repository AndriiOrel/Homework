def get_day_of_week():
    days = {
        1: "Monday",
        2: "Tuesday",
        3: "Wednesday",
        4: "Thursday",
        5: "Friday",
        6: "Saturday",
        7: "Sunday"
    }
    try:
        num = int(input("Enter a number (1-7): "))
        if 1 <= num <= 7:
            print(days[num])
        else:
            print("Error: Please enter a number between 1 and 7.")
    except ValueError:
        print("Error: Please enter a valid integer number.")

get_day_of_week()
