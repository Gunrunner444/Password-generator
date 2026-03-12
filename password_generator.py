# ============================================================
# Secure Password Generator — Desktop App
# ============================================================
# A modern, cryptographically-secure password generator built
# with Python and CustomTkinter.
#
# Dependencies:
#   pip install customtkinter pyperclip
#
# Usage:
#   python password_generator.py
# ============================================================

import string
import secrets
import customtkinter as ctk

# --------------- theme & appearance ---------------
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# --------------- constants ---------------
MIN_LENGTH = 4
MAX_LENGTH = 64
DEFAULT_LENGTH = 16
STRENGTH_COLORS = {
    "Weak": "#e74c3c",
    "Medium": "#f39c12",
    "Strong": "#2ecc71",
}


# ============================================================
#  Password logic
# ============================================================

def evaluate_strength(password: str) -> str:
    """Return 'Weak', 'Medium', or 'Strong' based on composition."""
    score = 0
    if len(password) >= 8:
        score += 1
    if len(password) >= 14:
        score += 1
    if any(c in string.ascii_uppercase for c in password):
        score += 1
    if any(c in string.ascii_lowercase for c in password):
        score += 1
    if any(c in string.digits for c in password):
        score += 1
    if any(c in string.punctuation for c in password):
        score += 1
    # score range: 0-6
    if score <= 2:
        return "Weak"
    if score <= 4:
        return "Medium"
    return "Strong"


def generate_password(length: int, use_symbols: bool, use_numbers: bool) -> str:
    """Generate a cryptographically-secure random password.

    Always includes upper- and lowercase letters. Symbols and digits
    are added based on the toggle flags.  The generator guarantees at
    least one character from every enabled category so no password is
    ever trivially weak.
    """
    # Build the character pool
    pool = string.ascii_letters          # always include letters
    required: list[str] = [
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.ascii_lowercase),
    ]

    if use_numbers:
        pool += string.digits
        required.append(secrets.choice(string.digits))

    if use_symbols:
        pool += string.punctuation
        required.append(secrets.choice(string.punctuation))

    # Ensure minimum viable length
    length = max(length, len(required))

    # Fill the rest randomly from the full pool
    remaining = length - len(required)
    password_chars = required + [secrets.choice(pool) for _ in range(remaining)]

    # Shuffle using Fisher-Yates (secrets-based)
    for i in range(len(password_chars) - 1, 0, -1):
        j = secrets.randbelow(i + 1)
        password_chars[i], password_chars[j] = password_chars[j], password_chars[i]

    return "".join(password_chars)


# ============================================================
#  Application UI
# ============================================================

class PasswordGeneratorApp(ctk.CTk):
    """Main application window."""

    def __init__(self) -> None:
        super().__init__()

        # ---- window settings ----
        self.title("Secure Password Generator")
        self.geometry("520x580")
        self.minsize(440, 540)
        self.resizable(True, True)

        # ---- state variables ----
        self.length_var = ctk.IntVar(value=DEFAULT_LENGTH)
        self.symbols_var = ctk.BooleanVar(value=True)
        self.numbers_var = ctk.BooleanVar(value=True)

        # ---- build the interface ----
        self._build_ui()

        # Generate an initial password on launch
        self._on_generate()

    # ----------------------------------------------------------
    #  UI construction
    # ----------------------------------------------------------

    def _build_ui(self) -> None:
        """Lay out all widgets inside a responsive padded frame."""
        # Main container
        self.container = ctk.CTkFrame(self, corner_radius=16)
        self.container.pack(fill="both", expand=True, padx=20, pady=20)
        self.container.grid_columnconfigure(0, weight=1)

        row = 0

        # ---- Title ----
        title = ctk.CTkLabel(
            self.container,
            text="🔐  Secure Password Generator",
            font=ctk.CTkFont(size=22, weight="bold"),
        )
        title.grid(row=row, column=0, pady=(18, 4), sticky="n")
        row += 1

        subtitle = ctk.CTkLabel(
            self.container,
            text="Generate strong, random passwords instantly",
            font=ctk.CTkFont(size=13),
            text_color="gray",
        )
        subtitle.grid(row=row, column=0, pady=(0, 18), sticky="n")
        row += 1

        # ---- Password display ----
        self.password_entry = ctk.CTkEntry(
            self.container,
            font=ctk.CTkFont(family="Courier", size=17),
            height=48,
            justify="center",
            state="readonly",
            corner_radius=10,
        )
        self.password_entry.grid(row=row, column=0, padx=28, sticky="ew")
        row += 1

        # ---- Strength meter bar + label ----
        strength_frame = ctk.CTkFrame(self.container, fg_color="transparent")
        strength_frame.grid(row=row, column=0, padx=28, pady=(8, 0), sticky="ew")
        strength_frame.grid_columnconfigure(0, weight=1)

        self.strength_bar = ctk.CTkProgressBar(
            strength_frame, height=8, corner_radius=4
        )
        self.strength_bar.grid(row=0, column=0, sticky="ew", padx=(0, 10))
        self.strength_bar.set(0)

        self.strength_label = ctk.CTkLabel(
            strength_frame,
            text="",
            font=ctk.CTkFont(size=12, weight="bold"),
            width=70,
        )
        self.strength_label.grid(row=0, column=1)
        row += 1

        # ---- Length slider ----
        length_frame = ctk.CTkFrame(self.container, fg_color="transparent")
        length_frame.grid(row=row, column=0, padx=28, pady=(20, 0), sticky="ew")
        length_frame.grid_columnconfigure(1, weight=1)

        length_title = ctk.CTkLabel(
            length_frame,
            text="Password Length",
            font=ctk.CTkFont(size=14, weight="bold"),
        )
        length_title.grid(row=0, column=0, sticky="w")

        self.length_display = ctk.CTkLabel(
            length_frame,
            text=str(DEFAULT_LENGTH),
            font=ctk.CTkFont(size=14, weight="bold"),
            width=36,
        )
        self.length_display.grid(row=0, column=1, sticky="e")

        self.length_slider = ctk.CTkSlider(
            length_frame,
            from_=MIN_LENGTH,
            to=MAX_LENGTH,
            number_of_steps=MAX_LENGTH - MIN_LENGTH,
            variable=self.length_var,
            command=self._on_slider_move,
        )
        self.length_slider.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(6, 0))
        row += 1

        # ---- Toggles ----
        toggle_frame = ctk.CTkFrame(self.container, fg_color="transparent")
        toggle_frame.grid(row=row, column=0, padx=28, pady=(18, 0), sticky="ew")
        toggle_frame.grid_columnconfigure((0, 1), weight=1)

        self.symbols_check = ctk.CTkCheckBox(
            toggle_frame,
            text="Include Symbols (!@#…)",
            variable=self.symbols_var,
            font=ctk.CTkFont(size=13),
            command=self._on_generate,
        )
        self.symbols_check.grid(row=0, column=0, sticky="w")

        self.numbers_check = ctk.CTkCheckBox(
            toggle_frame,
            text="Include Numbers (0-9)",
            variable=self.numbers_var,
            font=ctk.CTkFont(size=13),
            command=self._on_generate,
        )
        self.numbers_check.grid(row=0, column=1, sticky="w")
        row += 1

        # ---- Buttons ----
        btn_frame = ctk.CTkFrame(self.container, fg_color="transparent")
        btn_frame.grid(row=row, column=0, padx=28, pady=(24, 0), sticky="ew")
        btn_frame.grid_columnconfigure((0, 1), weight=1)

        generate_btn = ctk.CTkButton(
            btn_frame,
            text="⟳  Generate Password",
            font=ctk.CTkFont(size=15, weight="bold"),
            height=44,
            corner_radius=10,
            command=self._on_generate,
        )
        generate_btn.grid(row=0, column=0, padx=(0, 8), sticky="ew")

        copy_btn = ctk.CTkButton(
            btn_frame,
            text="📋  Copy",
            font=ctk.CTkFont(size=15, weight="bold"),
            height=44,
            corner_radius=10,
            fg_color="#2b2b2b",
            hover_color="#3b3b3b",
            command=self._on_copy,
        )
        copy_btn.grid(row=0, column=1, padx=(8, 0), sticky="ew")
        row += 1

        # ---- Copied! confirmation ----
        self.copied_label = ctk.CTkLabel(
            self.container,
            text="",
            font=ctk.CTkFont(size=12),
            text_color="#2ecc71",
        )
        self.copied_label.grid(row=row, column=0, pady=(6, 0))
        row += 1

        # ---- Footer ----
        footer = ctk.CTkLabel(
            self.container,
            text="Passwords are generated using Python's secrets module\n"
                 "for cryptographic-grade randomness.",
            font=ctk.CTkFont(size=11),
            text_color="gray",
            justify="center",
        )
        footer.grid(row=row, column=0, pady=(16, 16), sticky="s")

    # ----------------------------------------------------------
    #  Event handlers
    # ----------------------------------------------------------

    def _on_slider_move(self, _value: float) -> None:
        """Update the length display label and regenerate."""
        self.length_display.configure(text=str(self.length_var.get()))
        self._on_generate()

    def _on_generate(self) -> None:
        """Generate a new password and refresh the display."""
        length = self.length_var.get()
        use_symbols = self.symbols_var.get()
        use_numbers = self.numbers_var.get()

        password = generate_password(length, use_symbols, use_numbers)

        # Update password field
        self.password_entry.configure(state="normal")
        self.password_entry.delete(0, "end")
        self.password_entry.insert(0, password)
        self.password_entry.configure(state="readonly")

        # Update strength meter
        strength = evaluate_strength(password)
        color = STRENGTH_COLORS[strength]
        fraction = {"Weak": 0.33, "Medium": 0.66, "Strong": 1.0}[strength]

        self.strength_bar.configure(progress_color=color)
        self.strength_bar.set(fraction)
        self.strength_label.configure(text=strength, text_color=color)

        # Clear any lingering "Copied!" text
        self.copied_label.configure(text="")

    def _on_copy(self) -> None:
        """Copy the current password to the system clipboard."""
        self.password_entry.configure(state="normal")
        password = self.password_entry.get()
        self.password_entry.configure(state="readonly")

        if not password:
            return

        # Use tkinter's built-in clipboard support (no extra dependency)
        self.clipboard_clear()
        self.clipboard_append(password)
        self.update()  # required on some platforms

        # Show confirmation
        self.copied_label.configure(text="✓ Copied to clipboard!")
        self.after(2000, lambda: self.copied_label.configure(text=""))


# ============================================================
#  Entry point
# ============================================================

if __name__ == "__main__":
    app = PasswordGeneratorApp()
    app.mainloop()
