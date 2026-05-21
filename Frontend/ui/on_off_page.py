import customtkinter as ctk
from components.status_card import StatusCard
from components.toggle_button import ToggleButton


class OnOffPage(ctk.CTkFrame):
    def __init__(self, parent, is_running, on_toggle, on_simulate_crash):
        super().__init__(
            parent,
            fg_color="#0f172a",
            corner_radius=0
        )

        self.is_running = is_running
        self.on_toggle = on_toggle
        self.on_simulate_crash = on_simulate_crash

        self.create_widgets()

    def create_widgets(self):
        title = ctk.CTkLabel(
            self,
            text="System Control",
            font=("Arial", 32, "bold"),
            text_color="white"
        )
        title.pack(anchor="w", padx=40, pady=(35, 5))

        subtitle = ctk.CTkLabel(
            self,
            text="Turn the AI trash sorting system ON or OFF.",
            font=("Arial", 16),
            text_color="#94a3b8"
        )
        subtitle.pack(anchor="w", padx=40, pady=(0, 30))

        status_text = "RUNNING" if self.is_running else "STOPPED"
        status_color = "#22c55e" if self.is_running else "#ef4444"

        self.status_card = StatusCard(
            self,
            title="Current System Status",
            status_text=status_text,
            description="This shows if the sorting machine is currently active."
        )
        self.status_card.pack(fill="x", padx=40, pady=20)

        self.status_card.update_status(status_text, status_color)

        toggle_label = ctk.CTkLabel(
            self,
            text="Main Power Control",
            font=("Arial", 18, "bold"),
            text_color="#e5e7eb"
        )
        toggle_label.pack(pady=(35, 15))

        self.toggle_button = ToggleButton(
            self,
            is_on=self.is_running,
            command=self.handle_toggle
        )
        self.toggle_button.pack(pady=10)

        crash_button = ctk.CTkButton(
            self,
            text="Simulate Crash",
            width=220,
            height=45,
            corner_radius=12,
            fg_color="#991b1b",
            hover_color="#7f1d1d",
            text_color="white",
            font=("Arial", 15, "bold"),
            command=self.handle_crash
        )
        crash_button.pack(pady=(35, 10))

    def handle_toggle(self, new_state):
        self.is_running = new_state
        self.on_toggle(new_state)

        if self.is_running:
            self.status_card.update_status("RUNNING", "#22c55e")
        else:
            self.status_card.update_status("STOPPED", "#ef4444")

    def handle_crash(self):
        self.is_running = False
        self.toggle_button.is_on = False
        self.toggle_button.update_style()
        self.status_card.update_status("STOPPED", "#ef4444")

        self.on_simulate_crash()