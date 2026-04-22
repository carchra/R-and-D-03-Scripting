# Description: GUI folder scanner (Nerdy stuff from Iron Lung by Markiplier)
import tkinter as tk
from tkinter import filedialog, ttk
import os
from PIL import Image, ImageTk

def fetch_folder():
    global selected_folder
    folder_path = filedialog.askdirectory()
    if folder_path:
        selected_folder = folder_path
        folder_label.config(text=f"Selected reef: {selected_folder}")
    else:
        folder_label.config(text="Camera did not detect any reef to check.")


def scan_folder():
    global selected_folder

    if not selected_folder:
        result_text.delete(1.0, tk.END)
        result_text.insert(tk.END, "[ERROR] No reef selected\n", "error")
        return

    result_text.delete("1.0", tk.END)

    files = [f for f in os.listdir(selected_folder)
             if f.endswith((".txt", ".log", ".csv"))]

    total_files = len(files)

    if total_files == 0:
        result_text.insert(tk.END, "[INFO] No readable files found.\n", "error")
        return

    progress["value"] = 0
    progress["maximum"] = total_files

    suspicious_words = [
        # Urgency / Pressure
        "urgent", "immediately", "asap", "action required", "important", "alert",

        # Account / Security
        "account", "account suspended", "account locked", "verify", "verification",
        "confirm", "security alert", "unauthorized", "suspicious activity",

        # Credentials
        "password", "username", "login", "signin", "credentials", "reset password",

        # Financial / Banking
        "bank", "credit card", "debit card", "payment", "transaction",
        "billing", "invoice", "refund", "transfer", "wire", "deposit",

        # Threat / Fear
        "suspended", "terminated", "blocked", "restricted", "penalty",
        "legal action", "fine", "court", "lawsuit",

        # Links / Actions
        "click here", "click below", "open link", "download", "attachment",
        "update", "upgrade", "install", "access now",

        # Personal Info Requests
        "ssn", "social security", "date of birth", "dob", "pin",
        "otp", "verification code", "security code",

        # Prize / Scam
        "winner", "won", "prize", "lottery", "free", "gift",
        "claim now", "limited offer",

        # Email Tricks
        "dear user", "dear customer", "official notice", "final warning",

        # Tech / IT Scams
        "virus detected", "malware", "system infected", "technical support",
        "remote access", "support team"
    ]

    def process_file(index):
        if index >= total_files:
            result_text.insert(tk.END, "\n[SCAN COMPLETE]\n", "safe")
            return

        filename = files[index]
        file_path = os.path.join(selected_folder, filename)

        try:
            with open(file_path, "r", encoding="utf-8") as f:
                text = f.read().lower()

            found = [word for word in suspicious_words if word in text]

            if found:
                result_text.insert(
                    tk.END,
                    f"[HULL BREACH] Enemy detected: {filename} - {', '.join(found)}\n",
                    "warning"
                )
            else:
                result_text.insert(
                    tk.END,
                    f"[^_^] Friend!: {filename}\n",
                    "safe"
                )

        except Exception as e:
            result_text.insert(
                tk.END,
                f"[OXYGEN] Error - {filename}: {str(e)}\n",
                "error"
            )

        progress["value"] = index + 1
        window.after(10, process_file, index + 1)

    process_file(0)

    for filename in os.listdir(selected_folder):
        if filename.endswith(".txt") or filename.endswith(".log") or filename.endswith(".csv"):
            file_path = os.path.join(selected_folder, filename)
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    text = f.read().lower()
                found = [word for word in suspicious_words if word in text] # Check which suspicious words exist in the designated file
                if found:
                    result_text.insert(tk.END, f"[HULL BREACH] Enemy detected: {filename} - {', '.join(found)}\n", "warning")
                else:
                    result_text.insert(tk.END, f"[^_^] Friend!: {filename}\n", "safe")
            except Exception as e:
                result_text.insert(tk.END, f"[OXYGEN] Error - {filename}: {str(e)}\n", "error")

# def clear_button():

def clear_output():
    result_text.delete("1.0", tk.END)
    progress["value"] = 0

    clear_btn = tk.Button(
        window,
        text="Reset Camera",
        command=clear_output,
        font=("ComicSans", 14, "bold"),
        bg="#300000",
        fg="red"
    )
    clear_btn.pack(pady=10)


def export_report():
    content = result_text.get("1.0", tk.END)

    if not content.strip():
        result_text.insert(tk.END, "[INFO] Nothing to export.\n", "error")
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )

    if file_path:
        try:
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(content)

            result_text.insert(tk.END, "[EXPORT SUCCESS] Report saved.\n", "safe")
        except Exception as e:
            result_text.insert(tk.END, f"[EXPORT ERROR] {str(e)}\n", "error")

# Begin window creation
window = tk.Tk() # GUI start cycle
window.title("Iron Lung SM-13") # Window title
window.geometry("600x400") # Window size
pil_image = Image.open("IronLungFilmTeaserTrailerIronLungInterior.webp")
tk_image = ImageTk.PhotoImage(pil_image)
window.configure(background="#420D09")

# Make image as background
bg_label = tk.Label(window,image=tk_image,bg="#420D09")
bg_label.pack(pady=5)
bg_label.place(x=0,y=0,relwidth=1, relheight=1)

# Title window
title=tk.Label(window, text="Iron Lung SM-13 (Folder Scanner)", font=("ComicSans", 14, "bold"), bg="#303234", fg="red") # Title label creation
title.pack(pady=10) # Place title in window

# Fetch button creation
fetch_btn = tk.Button(window, text="Fetch the folder", command=fetch_folder, font=("ComicSans", 14, "bold"), bg="#300000", fg="red")
fetch_btn.pack(pady=5)

# Show what folder is selected (or none)
folder_label = tk.Label(window, text="No folder selected", wraplength=650, fg="green", bg="#303234")
folder_label.pack(pady=5)


# Export Button
export_btn = tk.Button(window, text="Export Report", command=export_report, font=("ComicSans", 14, "bold"), bg="#300000", fg="red")
export_btn.pack(pady=5)

#
scan_btn = tk.Button(window, text="Scan the environment", command=scan_folder, font=("ComicSans", 14, "bold"), bg="#300000", fg="red")
scan_btn.pack(pady=10)

progress = ttk.Progressbar(window, orient="horizontal", length=400, mode="determinate")
progress.pack(pady=5)

result_text = tk.Text(window, width=70, height=20)
result_text.pack(pady=10)
result_text.config(background="black")
result_text.tag_config("warning", foreground="orange")
result_text.tag_config("safe", foreground="#90FF90")
result_text.tag_config("error", foreground="#FF0000")

clear_btn = tk.Button(window, text="Reset Camera", command=scan_folder, font=("ComicSans", 14, "bold"), bg="#300000", fg="red")
clear_btn.pack(pady=10)

window.mainloop()
