"""Lab 12, App 2: a working booklet order form to personalise."""

import tkinter as tk

# TRY 1: change the shop name, menu labels or prices.
SHOP_NAME = "Print Shop Order"
BASE_PRICE = 20_000
COLOUR_EXTRA = 15_000
BINDING_EXTRA = 10_000


def build_app(root):
    """Build the booklet form in root and return its controls."""
    root.title(SHOP_NAME)
    root.geometry("440x400")
    root.configure(bg="#f5f7fa")
    print_mode = tk.StringVar(master=root, value="Black-and-white")
    binding = tk.BooleanVar(master=root, value=False)
    # My addition: number of booklets, changed with the + and - buttons.
    quantity = tk.IntVar(master=root, value=1)
    result = tk.StringVar(master=root, value="Choose your booklet, then calculate.")

    def calculate_total():
        """Read the current choices and display the price of the order."""
        total = BASE_PRICE
        if print_mode.get() == "Colour":
            total += COLOUR_EXTRA
        if binding.get():
            total += BINDING_EXTRA
        # TRY 2: read another checkbox here, for example extra cover.
        count = quantity.get()
        total *= count
        result.set(f"Total for {count}: {total:,} VND")

    def add_quantity():
        """Add one booklet and recalculate the price."""
        quantity.set(quantity.get() + 1)
        calculate_total()

    def remove_quantity():
        """Remove one booklet (minimum 1) and recalculate the price."""
        if quantity.get() > 1:
            quantity.set(quantity.get() - 1)
        calculate_total()

    def reset_order():
        """Restore the default print_mode, binding choice and result message."""
        print_mode.set("Black-and-white")
        binding.set(False)
        quantity.set(1)
        # TRY 3: also reset any new choice you add.
        result.set("Choose your booklet, then calculate.")

    panel = tk.Frame(root, bg="#f5f7fa", padx=24, pady=20)
    panel.pack(fill="both", expand=True)
    tk.Label(panel, text=SHOP_NAME, font=("Arial", 19, "bold"),
             bg="#f5f7fa").grid(row=0, column=0, columnspan=2, pady=(0, 8))
    tk.Label(panel, text=f"Base booklet: {BASE_PRICE:,} VND",
             bg="#f5f7fa").grid(row=1, column=0, columnspan=2, pady=8)
    first_option_button = tk.Radiobutton(panel, text="Black-and-white", variable=print_mode,
                             value="Black-and-white", bg="#f5f7fa")
    first_option_button.grid(row=2, column=0, sticky="w", pady=6)
    second_option_button = tk.Radiobutton(panel, text=f"Colour (+{COLOUR_EXTRA:,})",
                           variable=print_mode, value="Colour", bg="#f5f7fa")
    second_option_button.grid(row=2, column=1, sticky="w", pady=6)
    binding_box = tk.Checkbutton(panel, text=f"Binding (+{BINDING_EXTRA:,})",
                              variable=binding, bg="#f5f7fa")
    binding_box.grid(row=3, column=0, columnspan=2, sticky="w", pady=8)
    quantity_frame = tk.Frame(panel, bg="#f5f7fa")
    quantity_frame.grid(row=4, column=0, columnspan=2, pady=4)
    tk.Label(quantity_frame, text="Quantity:", bg="#f5f7fa").grid(row=0, column=0, padx=5)
    minus_button = tk.Button(quantity_frame, text="-", width=3,
                             command=remove_quantity)
    minus_button.grid(row=0, column=1, padx=5)
    tk.Label(quantity_frame, textvariable=quantity, width=4,
             font=("Arial", 12, "bold"), bg="#f5f7fa").grid(row=0, column=2)
    plus_button = tk.Button(quantity_frame, text="+", width=3,
                            command=add_quantity)
    plus_button.grid(row=0, column=3, padx=5)
    calculate = tk.Button(panel, text="Calculate total", command=calculate_total)
    calculate.grid(row=5, column=0, padx=5, pady=12, sticky="ew")
    reset = tk.Button(panel, text="Reset", command=reset_order)
    reset.grid(row=5, column=1, padx=5, pady=12, sticky="ew")
    tk.Label(panel, textvariable=result, font=("Arial", 12, "bold"),
             fg="#176b87", bg="#f5f7fa", wraplength=380).grid(
                 row=6, column=0, columnspan=2, pady=10)
    return {"print_mode": print_mode, "binding": binding, "quantity": quantity,
            "result": result,
            "first_option_button": first_option_button, "second_option_button": second_option_button, "binding_box": binding_box,
            "plus": plus_button, "minus": minus_button,
            "calculate": calculate, "reset": reset}


if __name__ == "__main__":
    window = tk.Tk()
    build_app(window)
    window.mainloop()
