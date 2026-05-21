
import customtkinter as ctk
from ui.sidebar import Sidebar
from ui.on_off_page import OnOffPage
from ui.show_page import ShowPage
from ui.statistics_page import StatisticsPage
from ui.settings_page import SettingsPage
from services.settings_service import SettingsService
from services.statistics_service import StatisticsService
from services.notification_service import NotificationService


class TrashSortingApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("AI Trash Sorting System")
        self.geometry("1100x650")
        self.minsize(900, 550)

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("green")

        self.configure(fg_color="#0f172a")

        # Services
        self.notification_service = NotificationService()

        self.statistics_service = StatisticsService()

        self.settings_service = SettingsService()


        # System state
        self.is_system_running = False

        # Notification panel state
        self.notification_panel = None

        # Main layout
        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Sidebar
        self.sidebar = Sidebar(self, self.change_page)
        self.sidebar.grid(row=0, column=0, sticky="ns")

        # Right main area
        self.main_frame = ctk.CTkFrame(
            self,
            fg_color="#0f172a",
            corner_radius=0
        )
        self.main_frame.grid(row=0, column=1, sticky="nsew")

        self.main_frame.grid_rowconfigure(0, weight=0)
        self.main_frame.grid_rowconfigure(1, weight=1)
        self.main_frame.grid_columnconfigure(0, weight=1)

        # Top bar
        self.top_bar = ctk.CTkFrame(
            self.main_frame,
            height=60,
            fg_color="#0f172a",
            corner_radius=0
        )
        self.top_bar.grid(row=0, column=0, sticky="ew")

        self.top_bar.grid_columnconfigure(0, weight=1)

        self.notification_button = ctk.CTkButton(
            self.top_bar,
            text="🔔",
            width=45,
            height=40,
            corner_radius=12,
            fg_color="#111827",
            hover_color="#1f2937",
            text_color="white",
            font=("Arial", 20),
            command=self.toggle_notification_panel
        )
        self.notification_button.grid(row=0, column=1, padx=25, pady=10)

        # Page content area
        self.content_frame = ctk.CTkFrame(
            self.main_frame,
            fg_color="#0f172a",
            corner_radius=0
        )
        self.content_frame.grid(row=1, column=0, sticky="nsew")

        # Default page
        self.change_page("on_off")

    def clear_content(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()

    def change_page(self, page_name):
        self.clear_content()

        if page_name == "on_off":
            page = OnOffPage(
                self.content_frame,
                is_running=self.is_system_running,
                on_toggle=self.set_system_status,
                on_simulate_crash= self.simulate_crash,
            )
            page.pack(fill="both",expand=True)

        elif page_name == "show":
            page = ShowPage(self.content_frame)
            page.pack(fill="both",expand=True)

        elif page_name == "statistics":
            page = StatisticsPage(
                self.content_frame,
                statistics_service=self.statistics_service
            )
            page.pack(fill="both",expand=True)
        
        elif page_name == "settings":
            page = SettingsPage(
                self.content_frame,
                settings_service=self.settings_service,
                on_save_settings=self.apply_settings
            )
            page.pack(fill="both",expand=True)

        else:
            self.show_empty_page(page_name)
    
    def apply_settings(self,settings):
                theme_mode = settings.get("them_mode","dark")
                notification_enabled = settings.get("notification_enabled",True)

                ctk.set_appearance_mode(theme_mode)

                print("Settings Saved Successfully.")
                print(settings)

                if notification_enabled:
                    self.notification_service.add_notification(
                        "Settings saved Successfully.",
                        "info"
                    )

    def set_system_status(self, is_running):
        self.is_system_running = is_running

        if self.is_system_running:
            print("System is now ON")
            self.notification_service.add_notification(
                "System started successfully.",
                "info"
            )
        else:
            print("System is now OFF")
            self.notification_service.add_notification(
                "System stopped manually.",
                "warning"
            )

    def simulate_crash(self):
        self.is_system_running = False
        print("Critical Alert: Sorting system stopped because of blockage.")

        self.notification_service.add_notification(
            "Critical Alert: Sorting system stopped because of blockage.",
            "critical"
        )
        self.statistics_service.increment_crashes()
        self.refresh_current_page()

    def refresh_current_page(self):
        self.change_page("on_off")

    def toggle_notification_panel(self):
        if self.notification_panel is not None:
            self.notification_panel.destroy()
            self.notification_panel = None
            return

        self.notification_panel = ctk.CTkFrame(
            self.main_frame,
            width=360,
            height=300,
            fg_color="#111827",
            corner_radius=15
        )
        self.notification_panel.place(relx=1.0, y=60, anchor="ne", x=-25)

        title = ctk.CTkLabel(
            self.notification_panel,
            text="Notifications",
            font=("Arial", 18, "bold"),
            text_color="white"
        )
        title.pack(anchor="w", padx=18, pady=(15, 10))

        notifications = self.notification_service.load_notifications()

        if not notifications:
            empty_label = ctk.CTkLabel(
                self.notification_panel,
                text="No notifications yet.",
                font=("Arial", 14),
                text_color="#94a3b8"
            )
            empty_label.pack(padx=18, pady=20)
            return

        for notification in notifications[:5]:
            self.create_notification_item(notification)

    def create_notification_item(self, notification):
        level = notification.get("level", "info")

        if level == "critical":
            color = "#ef4444"
        elif level == "warning":
            color = "#eab308"
        else:
            color = "#22c55e"

        item = ctk.CTkFrame(
            self.notification_panel,
            fg_color="#1f2937",
            corner_radius=10
        )
        item.pack(fill="x", padx=15, pady=6)

        level_label = ctk.CTkLabel(
            item,
            text=level.upper(),
            font=("Arial", 12, "bold"),
            text_color=color
        )
        level_label.pack(anchor="w", padx=12, pady=(8, 0))

        message_label = ctk.CTkLabel(
            item,
            text=notification.get("message", ""),
            font=("Arial", 13),
            text_color="#e5e7eb",
            wraplength=300,
            justify="left"
        )
        message_label.pack(anchor="w", padx=12, pady=(2, 4))

        time_label = ctk.CTkLabel(
            item,
            text=notification.get("time", ""),
            font=("Arial", 11),
            text_color="#9ca3af"
        )
        time_label.pack(anchor="w", padx=12, pady=(0, 8))

    def show_empty_page(self, page_name):
        page_title = ctk.CTkLabel(
            self.content_frame,
            text=f"{page_name.upper()} PAGE",
            font=("Arial", 30, "bold"),
            text_color="white"
        )
        page_title.pack(pady=50)

        page_subtitle = ctk.CTkLabel(
            self.content_frame,
            text="This page UI will be created in the next steps.",
            font=("Arial", 16),
            text_color="#94a3b8"
        )
        page_subtitle.pack(pady=10)


if __name__ == "__main__":
    app = TrashSortingApp()
    app.mainloop()