import customtkinter as ctk


class ToggleButton(ctk.CTkButton):
    def __init__(self, parent, is_on=False, command=None):
        self.is_on = is_on
        self.toggle_command = command

        super().__init__(
            parent,
            text="",
            width=220,
            height=70,
            corner_radius=35,
            font=("Arial", 22, "bold"),
            command=self.toggle
        )

        self.update_style()

    def toggle(self):
        self.is_on = not self.is_on
        self.update_style()

        if self.toggle_command:
            self.toggle_command(self.is_on)

    def update_style(self):
        if self.is_on:
            self.configure(
                text="ON",
                fg_color="#22c55e",
                hover_color="#16a34a",
                text_color="white"
            )
        else:
            self.configure(
                text="OFF",
                fg_color="#ef4444",
                hover_color="#dc2626",
                text_color="white"
            )