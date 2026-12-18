"""Lab 12, App 1: run this file, then edit the TRY settings."""

import tkinter as tk

# TRY 1: give the counter your own purpose and starting value.
WINDOW_TITLE = "Water Tracker"
COUNTER_LABEL = "Cups of water today"
START_VALUE = 0
# TRY 2: change how much each click adds or removes.
STEP = 1
# My addition: the "+2" button refills a larger bottle (2 cups at once).
BIG_STEP = 2
# My addition: personal daily target, in cups.
TARGET = 8
ACCENT = "#176b87"


def build_app(root):
    """Build the counter in root and return its interactive controls."""
    root.title(WINDOW_TITLE)
    root.geometry("420x280")
    root.configure(bg="#f5f7fa")
    count = tk.IntVar(master=root, value=START_VALUE)
    status = tk.StringVar(master=root, value="Click a button to try the counter.")
    goal = tk.IntVar(master=root, value=TARGET)
    goal_text = tk.StringVar(master=root, value=str(TARGET))

    def add(amount, message):
        """Add amount to the count and report progress toward TARGET."""
        before = count.get()
        count.set(before + amount)
        if before < goal.get() <= count.get():
            status.set(f"Target reached: {goal.get()} cups. Well done!")
        elif count.get() >= goal.get():
            status.set(f"Above your target of {goal.get()} cups.")
        else:
            status.set(message)

    def increase():
        """Increase the displayed count by STEP."""
        add(STEP, "Count increased.")

    def increase_big():
        """Increase the count by BIG_STEP (a larger bottle)."""
        add(BIG_STEP, f"Larger bottle added: +{BIG_STEP}.")

    def decrease():
        """Decrease the count by STEP, keeping it at least zero."""
        count.set(max(0, count.get() - STEP))
        if count.get() == 0:
            status.set("The count cannot go below zero.")
        else:
            status.set("Count decreased.")

    def reset():
        """Restore the starting count and message."""
        count.set(START_VALUE)
        status.set("Back to the starting value.")

    def set_goal(event=None):
        """Read the goal textbox and use it as the new target."""
        text = goal_text.get().strip()
        if not text.isdigit() or int(text) < 1:
            status.set("Enter a whole number of cups, 1 or more.")
            return
        goal.set(int(text))
        if count.get() >= goal.get():
            status.set(f"Goal set to {goal.get()} cups (already reached).")
        else:
            status.set(f"Goal set to {goal.get()} cups.")

    tk.Label(root, text=COUNTER_LABEL, font=("Arial", 16, "bold"),
             bg="#f5f7fa").pack(pady=(24, 8))
    tk.Label(root, textvariable=count, font=("Arial", 36, "bold"),
             fg=ACCENT, bg="#f5f7fa").pack()
    buttons_frame = tk.Frame(root, bg="#f5f7fa")
    buttons_frame.pack(pady=12)
    minus_button = tk.Button(buttons_frame, text="-", width=7,
                             command=decrease)
    minus_button.grid(row=0, column=0, padx=5)
    plus_button = tk.Button(buttons_frame, text="+", width=7,
                            command=increase)
    plus_button.grid(row=0, column=1, padx=5)
    plus2_button = tk.Button(buttons_frame, text=f"+{BIG_STEP}", width=7,
                             command=increase_big)
    plus2_button.grid(row=0, column=2, padx=5)
    reset_button = tk.Button(buttons_frame, text="Reset", width=9,
                             command=reset)
    reset_button.grid(row=0, column=3, padx=5)
    goal_frame = tk.Frame(root, bg="#f5f7fa")
    goal_frame.pack()
    tk.Label(goal_frame, text="Goal (cups):", bg="#f5f7fa").grid(row=0, column=0)
    goal_entry = tk.Entry(goal_frame, textvariable=goal_text, width=6)
    goal_entry.grid(row=0, column=1, padx=5)
    goal_entry.bind("<Return>", set_goal)
    enter_button = tk.Button(goal_frame, text="Enter", command=set_goal)
    enter_button.grid(row=0, column=2)
    tk.Label(root, textvariable=status, bg="#f5f7fa",
             wraplength=380).pack(pady=8)
    # TRY 3: add another button or a message when a target is reached.
    return {"count": count, "status": status, "plus": plus_button,
            "plus2": plus2_button, "minus": minus_button,
            "reset": reset_button, "goal": goal,
            "goal_text": goal_text, "goal_entry": goal_entry,
            "enter": enter_button}


if __name__ == "__main__":
    window = tk.Tk()
    build_app(window)
    window.mainloop()
