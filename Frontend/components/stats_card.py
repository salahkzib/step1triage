import customtkinter as ctk


class StatsCard(ctk.CTkFrame):
    def __init__(self, parent, title, value, icon="📊", color="#22c55e"):
        super().__init__(
            parent,
            fg_color="#111827",
            corner_radius=18
        )

        icon_label = ctk.CTkLabel(
            self,
            text=icon,
            font=("Arial", 30)
        )
        icon_label.pack(anchor="w", padx=20, pady=(18, 5))

        title_label = ctk.CTkLabel(
            self,
            text=title,
            font=("Arial", 15, "bold"),
            text_color="#94a3b8"
        )
        title_label.pack(anchor="w", padx=20)

        value_label = ctk.CTkLabel(
            self,
            text=str(value),
            font=("Arial", 30, "bold"),
            text_color=color
        )
        value_label.pack(anchor="w", padx=20, pady=(5, 18))