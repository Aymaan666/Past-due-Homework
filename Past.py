print("===============================")
print("Daily Homework Planner")
print("===============================")
homework_time = int(input("Enter homework time (in minutes): "))
if homework_time > 60:
    set_plan = "Start now"
    print("You have a lot of homework to do. It's best to start now.")
else:
    set_plan = "You can take a break"
    print("You have a low amount of homework. You can take a break before starting.")