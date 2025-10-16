
import datetime

def get_time_slots(start_time, total_hours):
    """Generate hourly time slots based on start time and total hours."""
    slots = []
    current_time = start_time
    for _ in range(total_hours):
        end_time = (datetime.datetime.combine(datetime.date.today(), current_time)
                    + datetime.timedelta(hours=1)).time()
        slots.append((current_time.strftime("%I:%M %p"), end_time.strftime("%I:%M %p")))
        current_time = end_time
    return slots


def assign_tasks_to_slots(tasks, slots):
    """Assign tasks to available hourly slots based on priority."""
    schedule = []
    for i, (task, priority, difficulty) in enumerate(tasks):
        if i < len(slots):
            schedule.append({
                "Time": f"{slots[i][0]} - {slots[i][1]}",
                "Task": task,
                "Priority": priority,
                "Difficulty": difficulty
            })
    return schedule


def display_schedule(schedule):
    """Pretty-print the generated schedule."""
    print("\n--- Personalized Study Schedule ---\n")
    for s in schedule:
        print(f"{s['Time']} | {s['Task']}  (Priority: {s['Priority']}, Difficulty: {s['Difficulty']})")
    print("\n✅ Tip: Take a 10–15 min break every 2 hours for better focus!\n")


def main():
    print("🎯 Welcome to the AI-Powered Study Schedule Generator 🎯")

    name = input("Enter your name: ").strip()
    available_hours = int(input("How many hours can you study today? "))
    start_hour = int(input("Enter your preferred start time (24-hour format, e.g., 9 for 9 AM): "))

    start_time = datetime.time(start_hour, 0)
    num_tasks = int(input("How many subjects/tasks do you want to schedule? "))

    tasks = []
    for i in range(num_tasks):
        print(f"\nTask {i+1}:")
        task_name = input("Enter subject or task name: ").strip()
        priority = input("Priority level (High/Medium/Low): ").capitalize()
        difficulty = input("Difficulty level (Easy/Moderate/Hard): ").capitalize()
        tasks.append((task_name, priority, difficulty))

    priority_order = {"High": 1, "Medium": 2, "Low": 3}
    tasks.sort(key=lambda x: priority_order.get(x[1], 3))

    slots = get_time_slots(start_time, available_hours)
    schedule = assign_tasks_to_slots(tasks, slots)
    display_schedule(schedule)


if __name__ == "__main__":
    main()
