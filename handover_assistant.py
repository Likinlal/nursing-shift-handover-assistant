"""Educational nursing shift handover assistant.

Use fictional sample information only. This is not a clinical record system.
"""

from datetime import datetime


def ask_section(prompt):
    return input(prompt + ": ").strip()


def create_sbar():
    print("\n--- SBAR handover ---")
    return {
        "Situation": ask_section("Situation"),
        "Background": ask_section("Relevant background"),
        "Assessment": ask_section("Current assessment"),
        "Recommendation": ask_section("Recommendation / plan"),
    }


def collect_tasks():
    print("\n--- Pending tasks ---")
    tasks = []
    print("Enter tasks one by one. Leave the task blank to finish.")
    while True:
        task = input("Pending task: ").strip()
        if not task:
            break
        tasks.append(task)
    return tasks


def save_handover(sbar, tasks):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M")
    filename = f"handover_{timestamp}.txt"

    with open(filename, "w", encoding="utf-8") as file:
        file.write("NURSING SHIFT HANDOVER — EDUCATIONAL TEMPLATE\n")
        file.write("Use fictional information only.\n")
        file.write(f"Created: {datetime.now().isoformat(timespec='minutes')}\n\n")

        for heading, content in sbar.items():
            file.write(f"{heading}:\n{content or 'Not entered'}\n\n")

        file.write("Pending tasks:\n")
        if tasks:
            for number, task in enumerate(tasks, start=1):
                file.write(f"{number}. {task}\n")
        else:
            file.write("No tasks entered.\n")

    print(f"\nHandover saved to {filename}")


def main():
    print("Nursing Shift Handover Assistant")
    print("Educational prototype — do not enter real patient information.")
    sbar = create_sbar()
    tasks = collect_tasks()

    print("\n--- Review ---")
    for heading, content in sbar.items():
        print(f"{heading}: {content or 'Not entered'}")

    print("\nPending tasks:")
    for number, task in enumerate(tasks, start=1):
        print(f"{number}. {task}")

    confirm = input("\nSave this handover? (y/n): ").strip().lower()
    if confirm == "y":
        save_handover(sbar, tasks)
    else:
        print("Handover not saved.")


if __name__ == "__main__":
    main()
