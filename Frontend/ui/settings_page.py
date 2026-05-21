import customtkinter as ctk


class SettingsPage(ctk.CTkFrame):
    def __init__(self, parent, settings_service, on_save_settings):
        super().__init__(
            parent,
            fg_color="#0f172a",
            corner_radius=0
        )

        self.settings_service = settings_service
        self.on_save_settings = on_save_settings
        self.settings = self.settings_service.load_settings()

        self.create_widgets()

    def create_widgets(self):
        title = ctk.CTkLabel(
            self,
            text="App Settings",
            font=("Arial", 32, "bold"),
            text_color="white"
        )
        title.pack(anchor="w", padx=40, pady=(25, 5))

        subtitle = ctk.CTkLabel(
            self,
            text="Configure model paths, theme, notifications, and confidence threshold.",
            font=("Arial", 16),
            text_color="#94a3b8"
        )
        subtitle.pack(anchor="w", padx=40, pady=(0, 25))

        settings_card = ctk.CTkFrame(
            self,
            fg_color="#111827",
            corner_radius=18
        )
        settings_card.pack(fill="x", padx=40, pady=10)

        self.model_path_entry = self.create_input(
            settings_card,
            "Model Path",
            self.settings.get("model_path", "")
        )

        self.dataset_path_entry = self.create_input(
            settings_card,
            "Dataset Path",
            self.settings.get("dataset_path", "")
        )

        theme_label = ctk.CTkLabel(
            settings_card,
            text="Theme Mode",
            font=("Arial", 15, "bold"),
            text_color="#e5e7eb"
        )
        theme_label.pack(anchor="w", padx=25, pady=(18, 6))

        self.theme_option = ctk.CTkOptionMenu(
            settings_card,
            values=["dark", "light"],
            fg_color="#1f2937",
            button_color="#22c55e",
            button_hover_color="#16a34a"
        )
        self.theme_option.pack(fill="x", padx=25, pady=(0, 10))
        self.theme_option.set(self.settings.get("theme_mode", "dark"))

        self.notification_switch = ctk.CTkSwitch(
            settings_card,
            text="Enable Notifications",
            font=("Arial", 15, "bold"),
            text_color="#e5e7eb",
            progress_color="#22c55e"
        )
        self.notification_switch.pack(anchor="w", padx=25, pady=18)

        if self.settings.get("notifications_enabled", True):
            self.notification_switch.select()
        else:
            self.notification_switch.deselect()

        threshold_title = ctk.CTkLabel(
            settings_card,
            text="Confidence Threshold",
            font=("Arial", 15, "bold"),
            text_color="#e5e7eb"
        )
        threshold_title.pack(anchor="w", padx=25, pady=(10, 6))

        self.threshold_value_label = ctk.CTkLabel(
            settings_card,
            text=f"{int(self.settings.get('confidence_threshold', 0.75) * 100)}%",
            font=("Arial", 16, "bold"),
            text_color="#22c55e"
        )
        self.threshold_value_label.pack(anchor="w", padx=25)

        self.threshold_slider = ctk.CTkSlider(
            settings_card,
            from_=0.1,
            to=1.0,
            number_of_steps=90,
            progress_color="#22c55e",
            command=self.update_threshold_label
        )
        self.threshold_slider.pack(fill="x", padx=25, pady=(8, 20))
        self.threshold_slider.set(self.settings.get("confidence_threshold", 0.75))

        save_button = ctk.CTkButton(
            settings_card,
            text="Save Settings",
            height=45,
            corner_radius=12,
            fg_color="#22c55e",
            hover_color="#16a34a",
            text_color="white",
            font=("Arial", 15, "bold"),
            command=self.save_settings
        )
        save_button.pack(fill="x", padx=25, pady=(5, 25))

    def create_input(self, parent, label_text, default_value):
        label = ctk.CTkLabel(
            parent,
            text=label_text,
            font=("Arial", 15, "bold"),
            text_color="#e5e7eb"
        )
        label.pack(anchor="w", padx=25, pady=(18, 6))

        entry = ctk.CTkEntry(
            parent,
            height=42,
            corner_radius=10,
            fg_color="#1f2937",
            border_color="#374151",
            text_color="white"
        )
        entry.pack(fill="x", padx=25, pady=(0, 5))
        entry.insert(0, default_value)

        return entry

    def update_threshold_label(self, value):
        percentage = int(float(value) * 100)
        self.threshold_value_label.configure(text=f"{percentage}%")

    def save_settings(self):
        new_settings = {
            "model_path": self.model_path_entry.get(),
            "dataset_path": self.dataset_path_entry.get(),
            "theme_mode": self.theme_option.get(),
            "notifications_enabled": bool(self.notification_switch.get()),
            "confidence_threshold": round(float(self.threshold_slider.get()), 2)
        }

        self.settings_service.save_settings(new_settings)
        self.on_save_settings(new_settings)