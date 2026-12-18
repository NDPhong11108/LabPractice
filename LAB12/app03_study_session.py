"""Lab 12, App 3: a working registration form to adapt to your event."""

import tkinter as tk

# TRY 1: choose your own event and change the available session choices.
EVENT_NAME = "Study Session Sign-up"
# My addition: a third "Midnight" session choice.
SESSIONS = ("Morning", "Evening", "Midnight")
DEFAULT_MESSAGE = "Not signed up."


def build_app(root):
    """Build the registration form in root and return its controls."""
    root.title(EVENT_NAME)
    root.geometry("500x370")
    root.configure(bg="#f5f7fa")
    reminders = tk.BooleanVar(master=root, value=False)
    session = tk.StringVar(master=root, value=SESSIONS[0])
    message = tk.StringVar(master=root, value=DEFAULT_MESSAGE)
    panel = tk.Frame(root, bg="#f5f7fa", padx=24, pady=20)
    panel.pack(fill="both", expand=True)
    tk.Label(panel, text=EVENT_NAME, font=("Arial", 18, "bold"),
             bg="#f5f7fa").grid(row=0, column=0, columnspan=2, pady=(0, 18))
    tk.Label(panel, text="Your name:", bg="#f5f7fa").grid(
        row=1, column=0, sticky="w", pady=8)
    name_entry = tk.Entry(panel, width=28)
    name_entry.grid(row=1, column=1, sticky="ew", pady=8)

    def register():
        """Read the current form and show a confirmation or an empty-name error."""
        name = name_entry.get().strip()
        if not name:
            message.set("Please enter your name.")
            return
        # TRY 2: add another Entry, then read its current value here.
        message.set(f"Signed up: {name} | {session.get()} | reminders: {reminders.get()}")

    def reset_form():
        """Restore the name, checkbox, radio choice and confirmation message."""
        name_entry.delete(0, tk.END)
        reminders.set(False)
        session.set(SESSIONS[0])
        message.set(DEFAULT_MESSAGE)
        # TRY 3: reset any extra Entry or choice you add.

    reminders_box = tk.Checkbutton(panel, text="Receive reminders", variable=reminders,
                                bg="#f5f7fa")
    reminders_box.grid(row=2, column=0, columnspan=2, sticky="w", pady=8)
    choices = tk.Frame(panel, bg="#f5f7fa")
    choices.grid(row=3, column=0, columnspan=2, sticky="w", pady=8)
    radio_buttons = []
    for column, choice in enumerate(SESSIONS):
        radio = tk.Radiobutton(choices, text=choice, variable=session,
                               value=choice, bg="#f5f7fa")
        radio.grid(row=0, column=column, padx=(0, 14))
        radio_buttons.append(radio)
    register_button = tk.Button(panel, text="Register", command=register)
    register_button.grid(row=4, column=0, padx=5, pady=14, sticky="ew")
    reset_button = tk.Button(panel, text="Reset", command=reset_form)
    reset_button.grid(row=4, column=1, padx=5, pady=14, sticky="ew")
    tk.Label(panel, textvariable=message, wraplength=430, fg="#176b87",
             bg="#f5f7fa", justify="left").grid(
                 row=5, column=0, columnspan=2, sticky="w", pady=12)
    panel.columnconfigure(1, weight=1)
    return {"name": name_entry, "reminders": reminders, "session": session,
            "message": message, "register": register_button,
            "reset": reset_button, "radios": radio_buttons,
            "reminders_box": reminders_box}


if __name__ == "__main__":
    window = tk.Tk()
    build_app(window)
    window.mainloop()
