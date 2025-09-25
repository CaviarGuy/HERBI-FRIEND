import tkinter as tk
from tkinter import messagebox
import pandas as pd
import os
from datetime import datetime

# -----------------------------
# Excel file name
# -----------------------------
excel_file = 'video_metadata.xlsx'

# -----------------------------
# Function to save data
# -----------------------------
def save_data():
    site = site_entry.get()
    city = city_entry.get()
    weather = weather_entry.get()
    datetime_taken = datetime_entry.get()
    area = area_entry.get()

    # Simple validation
    if not (site and city and weather and datetime_taken and area):
        messagebox.showerror("Error", "Please fill all fields!")
        return

    # Prepare data
    data = {
        "Site": [site],
        "City": [city],
        "Weather": [weather],
        "DateTime": [datetime_taken],
        "FieldArea": [area]
    }

    df_new = pd.DataFrame(data)

    # If file exists, append; else create new
    if os.path.exists(excel_file):
        df_existing = pd.read_excel(excel_file)
        df_combined = pd.concat([df_existing, df_new], ignore_index=True)
    else:
        df_combined = df_new

    # Save to Excel
    df_combined.to_excel(excel_file, index=False)
    messagebox.showinfo("Success", f"Data saved to {excel_file}")
    root.destroy()  # close the window after saving

# -----------------------------
# GUI window
# -----------------------------
root = tk.Tk()
root.title("Video Metadata Entry")

# Labels and entries
tk.Label(root, text="Site / Field Name").grid(row=0, column=0, padx=10, pady=5, sticky='e')
site_entry = tk.Entry(root, width=30)
site_entry.grid(row=0, column=1, padx=10, pady=5)

tk.Label(root, text="City").grid(row=1, column=0, padx=10, pady=5, sticky='e')
city_entry = tk.Entry(root, width=30)
city_entry.grid(row=1, column=1, padx=10, pady=5)

tk.Label(root, text="Weather").grid(row=2, column=0, padx=10, pady=5, sticky='e')
weather_entry = tk.Entry(root, width=30)
weather_entry.grid(row=2, column=1, padx=10, pady=5)

tk.Label(root, text="Date & Time (YYYY-MM-DD HH:MM)").grid(row=3, column=0, padx=10, pady=5, sticky='e')
datetime_entry = tk.Entry(root, width=30)
datetime_entry.grid(row=3, column=1, padx=10, pady=5)
datetime_entry.insert(0, datetime.now().strftime("%Y-%m-%d %H:%M"))

tk.Label(root, text="Field Area (in acres)").grid(row=4, column=0, padx=10, pady=5, sticky='e')
area_entry = tk.Entry(root, width=30)
area_entry.grid(row=4, column=1, padx=10, pady=5)

# Submit button
submit_btn = tk.Button(root, text="Save Data", command=save_data)
submit_btn.grid(row=5, column=0, columnspan=2, pady=15)

root.mainloop()