# app_gui.py

import tkinter as tk
from tkinter import scrolledtext
import threading
import time
import notifier

class NotifierApp:
    def __init__(self, root):
        self.root = root
        self.root.title("📬 Gmail → WhatsApp Notifier")
        self.root.geometry("800x600")  # Increased size
        self.root.configure(bg="#1e1e2e")

        self.running = False

        # Custom Font Settings
        heading_font = ("Segoe UI", 22, "bold")
        label_font = ("Segoe UI", 14)
        button_font = ("Segoe UI", 13, "bold")
        log_font = ("Consolas", 12)

        # Title label
        tk.Label(root, text="📬 Email to WhatsApp Notifier", font=heading_font,
                 bg="#1e1e2e", fg="#f2f2f2").pack(pady=15)

        # Status label
        self.status_label = tk.Label(root, text="Status: Idle", bg="#1e1e2e", fg="#8be9fd", font=label_font)
        self.status_label.pack()

        # Buttons
        button_frame = tk.Frame(root, bg="#1e1e2e")
        button_frame.pack(pady=15)

        self.start_button = tk.Button(button_frame, text="▶ Start", command=self.start_notifier,
                                      bg="#50fa7b", fg="black", width=12, font=button_font)
        self.start_button.grid(row=0, column=0, padx=15)

        self.stop_button = tk.Button(button_frame, text="⏹ Stop", command=self.stop_notifier,
                                     bg="#ff5555", fg="black", width=12, font=button_font)
        self.stop_button.grid(row=0, column=1, padx=15)

        # Log display
        self.log_box = scrolledtext.ScrolledText(root, width=90, height=22, bg="#282a36", fg="#f8f8f2",
                                                 insertbackground="#f8f8f2", font=log_font, borderwidth=0)
        self.log_box.pack(padx=15, pady=20)

        self.log("🚀 Welcome to the Notifier!")

    def log(self, message):
        self.log_box.insert(tk.END, f"{time.strftime('%H:%M:%S')} - {message}\n")
        self.log_box.see(tk.END)

    def update_status(self, status):
        self.status_label.config(text=f"Status: {status}")

    def start_notifier(self):
        self.running = True
        self.log("🔄 Starting email checker...")
        self.update_status("Checking emails...")
        threading.Thread(target=self.run_checker, daemon=True).start()

    def stop_notifier(self):
        self.running = False
        self.log("🛑 Stopped.")
        self.update_status("Stopped")

    def run_checker(self):
        try:
            notifier.login_email()
            self.log("✅ Logged into Gmail.")
            self.update_status("Connected")
        except Exception as e:
            self.log(f"❌ Email login failed: {e}")
            self.update_status("Login Failed")
            return

        while self.running:
            subject = notifier.fetch_latest_email()
            if subject:
                self.log(f"📧 New email: {subject}")
                result = notifier.send_whatsapp_message(f"📬 New email: {subject}")
                self.log(result)
                if "exceeded the 9 daily messages limit" in result:
                    self.update_status("⚠️ Message limit reached")
            else:
                self.log("📭 No new email.")
            time.sleep(20)

if __name__ == "__main__":
    root = tk.Tk()
    app = NotifierApp(root)
    root.mainloop()


 