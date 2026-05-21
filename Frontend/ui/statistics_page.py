import customtkinter as ctk
from components.stats_card import StatsCard


class StatisticsPage(ctk.CTkFrame):
    def __init__(self, parent, statistics_service):
        super().__init__(
            parent,
            fg_color="#0f172a",
            corner_radius=0
        )

        self.statistics_service = statistics_service

        self.create_widgets()

    def create_widgets(self):
        title = ctk.CTkLabel(
            self,
            text="System Statistics",
            font=("Arial", 32, "bold"),
            text_color="white"
        )
        title.pack(anchor="w", padx=40, pady=(25, 5))

        subtitle = ctk.CTkLabel(
            self,
            text="Monitor waste classification numbers and system crash count.",
            font=("Arial", 16),
            text_color="#94a3b8"
        )
        subtitle.pack(anchor="w", padx=40, pady=(0, 25))

        self.cards_container = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        self.cards_container.pack(fill="both", expand=True, padx=40, pady=10)

        self.cards_container.grid_columnconfigure(0, weight=1)
        self.cards_container.grid_columnconfigure(1, weight=1)
        self.cards_container.grid_columnconfigure(2, weight=1)

        self.load_cards()

    def load_cards(self):
        statistics = self.statistics_service.load_statistics()

        cards = [
            ("Total Classified", statistics["total_classified"], "🧠", "#22c55e"),
            ("Plastics", statistics["plastics"], "🧴", "#38bdf8"),
            ("Cardboard", statistics["cardboard"], "📦", "#f59e0b"),
            ("Organic Waste", statistics["organic_waste"], "🍃", "#84cc16"),
            ("Paper", statistics["paper"], "📄", "#e5e7eb"),
            ("Textiles", statistics["textiles"], "👕", "#a78bfa"),
            ("Wood", statistics["wood"], "🪵", "#d97706"),
            ("System Crashes", statistics["system_crashes"], "🚨", "#ef4444"),
        ]

        row = 0
        column = 0

        for title, value, icon, color in cards:
            card = StatsCard(
                self.cards_container,
                title=title,
                value=value,
                icon=icon,
                color=color
            )
            card.grid(row=row, column=column, sticky="nsew", padx=10, pady=10)

            column += 1

            if column == 3:
                column = 0
                row += 1