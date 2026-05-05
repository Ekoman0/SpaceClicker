import customtkinter as ctk
import keyboard
import threading
import time
from tkinter import messagebox

class AutoClickerApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("SpaceClicker Pro")
        self.geometry("400x350")
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.is_running = False
        self.click_thread = None

        # UI Elements
        self.setup_ui()
        
        # Setup global hotkey for stopping
        keyboard.add_hotkey('q', self.stop_clicking)

    def setup_ui(self):
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure((0, 1, 2, 3, 4), weight=1)

        # Title
        self.label_title = ctk.CTkLabel(self, text="Space Auto-Clicker", font=ctk.CTkFont(size=24, weight="bold"))
        self.label_title.grid(row=0, column=0, padx=20, pady=(20, 10))

        # Interval Input
        self.label_interval = ctk.CTkLabel(self, text="Interval (seconds):")
        self.label_interval.grid(row=1, column=0, padx=20, pady=5)
        
        self.entry_interval = ctk.CTkEntry(self, placeholder_text="e.g. 1.5")
        self.entry_interval.insert(0, "1.0")
        self.entry_interval.grid(row=2, column=0, padx=20, pady=5)

        # Status Label
        self.label_status = ctk.CTkLabel(self, text="Status: Ready", text_color="gray")
        self.label_status.grid(row=3, column=0, padx=20, pady=5)

        # Buttons Frame
        self.button_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.button_frame.grid(row=4, column=0, padx=20, pady=20)

        self.btn_start = ctk.CTkButton(self.button_frame, text="Start", command=self.start_clicking, fg_color="#2ecc71", hover_color="#27ae60")
        self.btn_start.pack(side="left", padx=10)

        self.btn_stop = ctk.CTkButton(self.button_frame, text="Stop", command=self.stop_clicking, fg_color="#e74c3c", hover_color="#c0392b")
        self.btn_stop.pack(side="left", padx=10)

        # Info text
        self.label_info = ctk.CTkLabel(self, text="Press 'Q' anywhere to stop", font=ctk.CTkFont(size=12))
        self.label_info.grid(row=5, column=0, padx=20, pady=(0, 10))

    def start_clicking(self):
        if self.is_running:
            return

        try:
            interval = float(self.entry_interval.get())
            if interval <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid positive number for interval.")
            return

        self.is_running = True
        self.label_status.configure(text="Status: RUNNING", text_color="#2ecc71")
        self.btn_start.configure(state="disabled")
        self.entry_interval.configure(state="disabled")

        self.click_thread = threading.Thread(target=self.click_loop, args=(interval,), daemon=True)
        self.click_thread.start()

    def stop_clicking(self):
        if not self.is_running:
            return
            
        self.is_running = False
        self.label_status.configure(text="Status: STOPPED", text_color="#e74c3c")
        self.btn_start.configure(state="normal")
        self.entry_interval.configure(state="normal")

    def click_loop(self, interval):
        while self.is_running:
            keyboard.press_and_release('space')
            time.sleep(interval)

if __name__ == "__main__":
    app = AutoClickerApp()
    app.mainloop()
