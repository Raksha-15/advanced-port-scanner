import tkinter as tk
from tkinter import ttk
from tkinter import filedialog
from tkinter import messagebox

import socket
import time

from scanner import scan_ports


latest_results = []


def export_results():

    if not latest_results:
        messagebox.showinfo(
            "Info",
            "No scan results available."
        )
        return

    filename = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[
            ("Text Files", "*.txt")
        ]
    )

    if not filename:
        return

    with open(
        filename,
        "w",
        encoding="utf-8"
    ) as file:

        for port, service, banner in latest_results:

            file.write(
                f"Port {port} OPEN ({service})\n"
            )

            file.write(
                f"Banner: {banner}\n\n"
            )

    messagebox.showinfo(
        "Success",
        "Results exported successfully."
    )


def start_scan():

    global latest_results

    target = target_entry.get().strip()

    if not target:

        messagebox.showerror(
            "Error",
            "Please enter a target."
        )

        return

    try:

        resolved_ip = socket.gethostbyname(
            target
        )

    except:

        messagebox.showerror(
            "Error",
            "Invalid hostname or IP address."
        )

        return

    try:

        start_port = int(
            start_port_entry.get()
        )

        end_port = int(
            end_port_entry.get()
        )

    except ValueError:

        messagebox.showerror(
            "Error",
            "Ports must be numbers."
        )

        return

    if start_port < 1 or end_port > 65535:

        messagebox.showerror(
            "Error",
            "Port range must be between 1 and 65535."
        )

        return

    if start_port > end_port:

        messagebox.showerror(
            "Error",
            "Start port must be less than or equal to End port."
        )

        return

    result_box.delete(
        "1.0",
        tk.END
    )

    progress["value"] = 0
    root.update()

    start_time = time.time()

    result_box.insert(
        tk.END,
        f"Target: {target}\n"
    )

    result_box.insert(
        tk.END,
        f"Resolved IP: {resolved_ip}\n\n"
    )

    result_box.insert(
        tk.END,
        "Scanning...\n\n"
    )

    root.update()

    results = scan_ports(
        resolved_ip,
        start_port,
        end_port
    )

    latest_results = results

    elapsed = round(
        time.time() - start_time,
        2
    )

    progress["value"] = 100

    if len(results) >= 10:
        risk = "High"

    elif len(results) >= 5:
        risk = "Medium"

    else:
        risk = "Low"

    result_box.insert(
        tk.END,
        "============================\n"
    )

    result_box.insert(
        tk.END,
        "SCAN SUMMARY\n"
    )

    result_box.insert(
        tk.END,
        "============================\n"
    )

    result_box.insert(
        tk.END,
        f"Open Ports Found : {len(results)}\n"
    )

    result_box.insert(
        tk.END,
        f"Scan Duration    : {elapsed} sec\n"
    )

    result_box.insert(
        tk.END,
        f"Risk Level       : {risk}\n\n"
    )

    if not results:

        result_box.insert(
            tk.END,
            "No open ports found.\n"
        )

    else:

        result_box.insert(
            tk.END,
            "OPEN PORTS\n"
        )

        result_box.insert(
            tk.END,
            "----------------------------\n\n"
        )

        for (
            port,
            service,
            banner
        ) in results:

            result_box.insert(
                tk.END,
                f"Port {port} OPEN ({service})\n"
            )

            result_box.insert(
                tk.END,
                f"Banner: {banner}\n\n"
            )


root = tk.Tk()

root.title(
    "Advanced Port Scanner"
)

root.geometry(
    "750x650"
)

root.resizable(
    False,
    False
)

title = tk.Label(
    root,
    text="Advanced Port Scanner",
    font=("Arial", 18, "bold")
)

title.pack(
    pady=10
)

tk.Label(
    root,
    text="Target Hostname / IP"
).pack()

target_entry = tk.Entry(
    root,
    width=40
)

target_entry.pack(
    pady=5
)

tk.Label(
    root,
    text="Start Port"
).pack()

start_port_entry = tk.Entry(
    root,
    width=15
)

start_port_entry.pack(
    pady=5
)

tk.Label(
    root,
    text="End Port"
).pack()

end_port_entry = tk.Entry(
    root,
    width=15
)

end_port_entry.pack(
    pady=5
)

scan_button = ttk.Button(
    root,
    text="Start Scan",
    command=start_scan
)

scan_button.pack(
    pady=10
)

export_button = ttk.Button(
    root,
    text="Export Results",
    command=export_results
)

export_button.pack(
    pady=5
)

progress = ttk.Progressbar(
    root,
    orient="horizontal",
    length=400,
    mode="determinate"
)

progress.pack(
    pady=10
)

result_box = tk.Text(
    root,
    width=90,
    height=25
)

result_box.pack(
    pady=10
)

root.mainloop()