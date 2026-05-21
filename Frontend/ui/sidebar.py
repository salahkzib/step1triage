import customtkinter as ctk


class Sidebar(ctk.CTkFrame):
    def __init__(self, parent, on_page_change):
        super().__init__(
            parent,
            width=220,
            corner_radius=0,
            fg_color="#111827"
        )

        self.on_page_change = on_page_change

        self.create_widgets()

    def create_widgets(self):
        title = ctk.CTkLabel(
            self,
            text="TRASH AI",
            font=("Arial", 24, "bold"),
            text_color="#22c55e"
        )
        title.pack(pady=(30, 10))

        subtitle = ctk.CTkLabel(
            self,
            text="Sorting System",
            font=("Arial", 13),
            text_color="#9ca3af"
        )
        subtitle.pack(pady=(0, 30))

        self.create_nav_button("ON/OFF", "on_off")
        self.create_nav_button("Show", "show")
        self.create_nav_button("Statistics", "statistics")
        self.create_nav_button("Settings", "settings")

    def create_nav_button(self, text, page_name):
        button = ctk.CTkButton(
            self,
            text=text,
            height=45,
            corner_radius=12,
            fg_color="transparent",
            hover_color="#1f2937",
            text_color="#e5e7eb",
            anchor="w",
            command=lambda: self.on_page_change(page_name)
        )

        button.pack(fill="x", padx=20, pady=8)