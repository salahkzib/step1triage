import customtkinter as ctk


class ShowPage(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(
            parent,
            fg_color="#0f172a",
            corner_radius=0
        )

        self.predicted_class = "No prediction yet"
        self.confidence = 0
        self.advice = "Start the system or connect the AI model later to see material advice."

        self.create_widgets()

    def create_widgets(self):
        title = ctk.CTkLabel(
            self,
            text="Waste Classification Preview",
            font=("Arial", 32, "bold"),
            text_color="white"
        )
        title.pack(anchor="w", padx=40, pady=(25, 5))

        subtitle = ctk.CTkLabel(
            self,
            text="This page will show the camera/image preview and AI prediction result.",
            font=("Arial", 16),
            text_color="#94a3b8"
        )
        subtitle.pack(anchor="w", padx=40, pady=(0, 25))

        main_container = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        main_container.pack(fill="both", expand=True, padx=40, pady=10)

        main_container.grid_columnconfigure(0, weight=2)
        main_container.grid_columnconfigure(1, weight=1)
        main_container.grid_rowconfigure(0, weight=1)

        # Left image preview card
        preview_card = ctk.CTkFrame(
            main_container,
            fg_color="#111827",
            corner_radius=18
        )
        preview_card.grid(row=0, column=0, sticky="nsew", padx=(0, 20))

        preview_title = ctk.CTkLabel(
            preview_card,
            text="Image / Camera Preview",
            font=("Arial", 20, "bold"),
            text_color="#e5e7eb"
        )
        preview_title.pack(anchor="w", padx=25, pady=(20, 10))

        self.preview_area = ctk.CTkFrame(
            preview_card,
            fg_color="#1f2937",
            corner_radius=16
        )
        self.preview_area.pack(fill="both", expand=True, padx=25, pady=(5, 25))

        preview_text = ctk.CTkLabel(
            self.preview_area,
            text="No image selected yet\n\nLater: camera preview or uploaded waste image",
            font=("Arial", 18),
            text_color="#94a3b8",
            justify="center"
        )
        preview_text.place(relx=0.5, rely=0.5, anchor="center")

        # Right result card
        result_card = ctk.CTkFrame(
            main_container,
            fg_color="#111827",
            corner_radius=18
        )
        result_card.grid(row=0, column=1, sticky="nsew")

        result_title = ctk.CTkLabel(
            result_card,
            text="AI Result",
            font=("Arial", 22, "bold"),
            text_color="#22c55e"
        )
        result_title.pack(anchor="w", padx=25, pady=(25, 20))

        class_label = ctk.CTkLabel(
            result_card,
            text="Predicted Class",
            font=("Arial", 14, "bold"),
            text_color="#9ca3af"
        )
        class_label.pack(anchor="w", padx=25)

        self.class_value_label = ctk.CTkLabel(
            result_card,
            text=self.predicted_class,
            font=("Arial", 24, "bold"),
            text_color="white"
        )
        self.class_value_label.pack(anchor="w", padx=25, pady=(5, 20))

        confidence_label = ctk.CTkLabel(
            result_card,
            text="Confidence",
            font=("Arial", 14, "bold"),
            text_color="#9ca3af"
        )
        confidence_label.pack(anchor="w", padx=25)

        self.confidence_value_label = ctk.CTkLabel(
            result_card,
            text=f"{self.confidence}%",
            font=("Arial", 24, "bold"),
            text_color="#22c55e"
        )
        self.confidence_value_label.pack(anchor="w", padx=25, pady=(5, 10))

        self.confidence_bar = ctk.CTkProgressBar(
            result_card,
            height=14,
            corner_radius=10,
            progress_color="#22c55e"
        )
        self.confidence_bar.pack(fill="x", padx=25, pady=(0, 25))
        self.confidence_bar.set(0)

        advice_label = ctk.CTkLabel(
            result_card,
            text="Material Advice",
            font=("Arial", 14, "bold"),
            text_color="#9ca3af"
        )
        advice_label.pack(anchor="w", padx=25)

        self.advice_text = ctk.CTkLabel(
            result_card,
            text=self.advice,
            font=("Arial", 14),
            text_color="#e5e7eb",
            wraplength=260,
            justify="left"
        )
        self.advice_text.pack(anchor="w", padx=25, pady=(8, 25))

        simulate_button = ctk.CTkButton(
            result_card,
            text="Simulate Result",
            height=42,
            corner_radius=12,
            fg_color="#22c55e",
            hover_color="#16a34a",
            text_color="white",
            font=("Arial", 15, "bold"),
            command=self.simulate_result
        )
        simulate_button.pack(fill="x", padx=25, pady=(10, 25))

    def simulate_result(self):
        self.predicted_class = "Plastic"
        self.confidence = 87
        self.advice = "Plastic can be recycled. Keep it clean and separate it from organic waste."

        self.class_value_label.configure(text=self.predicted_class)
        self.confidence_value_label.configure(text=f"{self.confidence}%")
        self.confidence_bar.set(self.confidence / 100)
        self.advice_text.configure(text=self.advice)