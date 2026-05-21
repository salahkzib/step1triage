import customtkinter as ctk


class StatusCard(ctk.CTkFrame):
    def __init__(self, parent, title, status_text, description):
        super().__init__(
            parent,
            fg_color="#111827",
            corner_radius=18
        )

        self.title_label = ctk.CTkLabel(
            self,
            text=title,
            font=("Arial", 18, "bold"),
            text_color="#e5e7eb"
        )
        self.title_label.pack(anchor="w", padx=25, pady=(20, 5))

        self.status_label = ctk.CTkLabel(
            self,
            text=status_text,
            font=("Arial", 32, "bold"),
            text_color="#22c55e"
        )
        self.status_label.pack(anchor="w", padx=25, pady=5)

        self.description_label = ctk.CTkLabel(
            self,
            text=description,
            font=("Arial", 14),
            text_color="#94a3b8"
        )
        self.description_label.pack(anchor="w", padx=25, pady=(5, 20))

    def update_status(self, status_text, color):
        self.status_label.configure(
            text=status_text,
            text_color=color
        )