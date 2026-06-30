import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd

# Load CSV File

try:
    df = pd.read_csv("airline_data.csv")
except FileNotFoundError:
    messagebox.showerror(
        "Error",
        "airline_data.csv file not found!"
    )
    exit()

# Search Function

def search_data():

    option = search_option.get()
    value = search_entry.get().strip()

    result_text.delete("1.0", tk.END)

    if value == "":
        messagebox.showwarning(
            "Input Error",
            "Please enter a search value."
        )
        return

    # Search by Passenger ID
    if option == "Passenger ID":

        result = df[
            df["Passenger_ID"].astype(str).str.upper() == value.upper()
        ]

        if result.empty:
            result_text.insert(tk.END, "Passenger Not Found!")
            return

        row = result.iloc[0]

        output = f"""
Passenger Details
---------------------------------------
Passenger ID : {row['Passenger_ID']}
Passenger Name : {row['Passenger_Name']}
Age : {row['Age']}
Gender : {row['Gender']}
Flight Number : {row['Flight_No']}
Source : {row['Source']}
Destination : {row['Destination']}
Month : {row['Month']}
Year : {row['Year']}
Ticket Price : ₹{row['Ticket_Price']}
"""

        result_text.insert(tk.END, output)

    # Search by Month/Year
    else:

        try:
            month, year = value.split("/")
        except:
            messagebox.showerror(
                "Format Error",
                "Enter Month/Year\nExample: January/2025"
            )
            return

        result = df[
            (df["Month"].str.lower() == month.lower()) &
            (df["Year"].astype(str) == year)
        ]

        if result.empty:
            result_text.insert(tk.END, "No Records Found!")
            return

        total = len(result)
        average = result["Ticket_Price"].mean()
        maximum = result["Ticket_Price"].max()
        minimum = result["Ticket_Price"].min()

        output = f"""
Monthly Statistics
---------------------------------------
Month : {month}
Year : {year}
Total Passengers : {total}
Average Ticket Price : ₹{average:.2f}
Highest Ticket Price : ₹{maximum}
Lowest Ticket Price : ₹{minimum}
"""
        result_text.insert(tk.END, output)



# Clear Function

def clear_data():
    search_entry.delete(0, tk.END)
    result_text.delete("1.0", tk.END)



# Main Window

root = tk.Tk()
root.title("Airline Passenger Lookup System")
root.geometry("750x550")
root.configure(bg="white")
root.resizable(False, False)




# Title

title = tk.Label(
    root,
    text="Airline Passenger Data Lookup System",
    font=("Arial", 18, "bold"),
    bg="white",
    fg="navy"
)
title.pack(pady=20)




# Search Frame

search_frame = tk.Frame(root, bg="white")
search_frame.pack(pady=10)





option_label = tk.Label(
    search_frame,
    text="Search By",
    bg="white",
    font=("Arial",11)
)

option_label.grid(row=0,column=0,padx=5)

search_option = ttk.Combobox(
    search_frame,
    values=[
        "Passenger ID",
        "Month/Year"
    ],
    width=18,
    state="readonly"
)

search_option.current(0)

search_option.grid(
    row=0,
    column=1,
    padx=10
)




search_entry = tk.Entry(
    search_frame,
    width=30,
    font=("Arial",11)
)

search_entry.grid(
    row=0,
    column=2,
    padx=10
)





search_button = tk.Button(
    search_frame,
    text="Search",
    bg="green",
    fg="white",
    width=12,
    command=search_data
)

search_button.grid(
    row=0,
    column=3,
    padx=10
)



clear_button = tk.Button(
    search_frame,
    text="Clear",
    bg="red",
    fg="white",
    width=12,
    command=clear_data
)

clear_button.grid(
    row=0,
    column=4,
    padx=10
)





result_label = tk.Label(
    root,
    text="Search Results",
    font=("Arial",13,"bold"),
    bg="white"
)

result_label.pack(pady=10)



result_text = tk.Text(
    root,
    width=90,
    height=20,
    font=("Consolas",11)
)

result_text.pack(pady=10)




root.mainloop()