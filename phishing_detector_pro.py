import tkinter as tk
from tkinter import ttk, filedialog
import re

def check_phishing():
    url = entry.get()
    score = 0
    reasons = []

    if not url.startswith("https"):
        score += 1
        reasons.append("No HTTPS")

    if len(url) > 30:
        score += 1
        reasons.append("Long URL")

    keywords = ["login","verify","secure","account","update","bank","signin"]
    for word in keywords:
        if word in url.lower():
            score += 1
            reasons.append(f"Suspicious keyword: {word}")

    if re.search(r"\d+\.\d+\.\d+\.\d+", url):
        score += 1
        reasons.append("IP address used")

    if url.count(".") > 3:
        score += 1
        reasons.append("Too many subdomains")

    if "@" in url:
        score += 1
        reasons.append("@ symbol detected")

    progress['value'] = score * 15

    if score >= 4:
        result = "HIGH RISK ⚠️"
        color = "#ff4d4d"
    elif score >= 2:
        result = "SUSPICIOUS ⚠️"
        color = "#ffcc00"
    else:
        result = "SAFE ✅"
        color = "#00cc66"

    report = f"URL: {url}\n\nRisk Score: {score}\nResult: {result}\n\nReasons:\n"
    report += "\n".join(reasons)

    output.config(text=report, fg=color)


def copy_report():
    root.clipboard_clear()
    root.clipboard_append(output.cget("text"))


def save_report():
    file = filedialog.asksaveasfilename(defaultextension=".txt")
    if file:
        with open(file, "w") as f:
            f.write(output.cget("text"))


# UI
root = tk.Tk()
root.title("Phishing Detector Pro")
root.geometry("450x500")
root.configure(bg="#1e1e1e")

title = tk.Label(
    root,
    text="Phishing Website Detector PRO",
    font=("Arial",14,"bold"),
    bg="#1e1e1e",
    fg="white"
)
title.pack(pady=10)

tk.Label(root, text="Enter Website URL", bg="#1e1e1e", fg="white").pack()

entry = tk.Entry(root, width=45)
entry.pack(pady=5)

tk.Button(root, text="Scan Website", command=check_phishing).pack(pady=8)

progress = ttk.Progressbar(root, length=320, maximum=100)
progress.pack(pady=10)

output = tk.Label(
    root,
    text="",
    justify="left",
    bg="#1e1e1e",
    fg="white",
    wraplength=400
)
output.pack(pady=10)

tk.Button(root, text="Copy Report", command=copy_report).pack(pady=3)
tk.Button(root, text="Export Report", command=save_report).pack(pady=3)

root.mainloop()