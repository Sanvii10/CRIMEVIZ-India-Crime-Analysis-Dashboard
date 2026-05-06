import io
import math
import json
import os
import numpy as np
import pandas as pd
import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from PIL import Image, ImageTk, ImageDraw, ImageFont

IMAGE_PATH   = "/Users/yashvichauhan/Desktop/python/crime.jpg"
FILE_NOV     = "/Users/yashvichauhan/Desktop/python/crime_data1.csv"
FILE_DEC     = "/Users/yashvichauhan/Desktop/python/crime_data2.csv"
def load_data():
    try:
        df1 = pd.read_excel(FILE_NOV)
        df2 = pd.read_excel(FILE_DEC)
        df1["Month"] = "November"
        df2["Month"] = "December"
        df = pd.concat([df1, df2], ignore_index=True)
        df.columns = df.columns.str.strip()
        df.rename(columns={
            "Major Heads":              "Crime Type",
            "During the current month": "Cases",
            "Heads of Crime":           "Category"
        }, inplace=True)
        for col in ["Crime Type", "Cases"]:
            if col not in df.columns:
                print(f"Missing: {col}")
                return None
        df["Cases"]      = pd.to_numeric(df["Cases"], errors="coerce")
        df["Crime Type"] = df["Crime Type"].astype(str).str.strip()
        df = df.dropna(subset=["Cases", "Crime Type"])
        df = df[df["Crime Type"] != "nan"]
        print(f"Loaded {len(df)} rows")
        return df
    except Exception as e:
        print("ERROR:", e)
        return None

df = load_data()
if df is None:
    print("Could not load data.")
    exit()

crime_categories = (["All"] + sorted(df["Category"].dropna().unique().tolist())
                    if "Category" in df.columns else ["All"])
crime_types = ["All"] + sorted(df["Crime Type"].dropna().unique().tolist())

plt.rcParams.update({
    "text.color": "black", "axes.labelcolor": "black",
    "xtick.color": "black", "ytick.color": "black",
    "axes.titlecolor": "black", "axes.edgecolor": "black",
    "figure.facecolor": "white", "axes.facecolor": "#f9f9f9",
    "legend.labelcolor": "black", "legend.facecolor": "white",
    "legend.edgecolor": "black",
})

def build_banner(width=700, height=110):
    img  = Image.new("RGB", (width, height), "#1a1a2e")
    draw = ImageDraw.Draw(img)
    for y in range(height):
        t = y / height
        draw.line([(0, y), (width, y)],
                  fill=(int(26+(40-26)*t), int(26+(30-26)*t), int(46+(60-46)*t)))
    draw.rectangle([0, 0, width, 5], fill="#f5c518")
    cx, cy, R = 65, 55, 38
    draw.ellipse([cx-R, cy-R, cx+R, cy+R], outline="#f5c518", width=3)
    draw.ellipse([cx-6, cy-6, cx+6, cy+6], fill="#f5c518")
    for i in range(24):
        angle = math.radians(i * 15)
        draw.line([cx+int(8*math.cos(angle)), cy+int(8*math.sin(angle)),
                   cx+int(R*math.cos(angle)), cy+int(R*math.sin(angle))],
                  fill="#f5c518", width=1)
    bx, by = 140, 15
    draw.polygon([(bx+25,by),(bx+50,by),(bx+60,by+35),(bx+37,by+72),(bx+13,by+35)],
                 outline="#f5c518", fill="#243060")
    draw.text((bx+22, by+22), "IPC",   fill="#f5c518")
    draw.text((bx+17, by+44), "INDIA", fill="#cccccc")
    draw.ellipse([width-42, 14, width-14, 42], fill="#cc0000")
    draw.text((width-32, 20), "!", fill="white")
    try:
        ft = ImageFont.truetype("/System/Library/Fonts/Supplemental/Georgia.ttf", 22)
        fs = ImageFont.truetype("/System/Library/Fonts/Supplemental/Georgia.ttf", 13)
        fx = ImageFont.truetype("/System/Library/Fonts/Supplemental/Georgia.ttf", 10)
    except Exception:
        ft = fs = fx = ImageFont.load_default()
    draw.text((210, 18), "INDIA CRIME ANALYTICS DASHBOARD", fill="#f5c518", font=ft)
    draw.text((210, 50), "NATIONAL CRIME RECORDS BUREAU - MONTHLY REPORT", fill="#cccccc", font=fs)
    draw.text((210, 74), "Data: November & December  |  Reported Cases by Crime Type", fill="#aaaaaa", font=fx)
    draw.rectangle([0, height-4, width, height], fill="#f5c518")
    return ImageTk.PhotoImage(img)

root = tk.Tk()
root.title("Crime Analytics - Login")
root.geometry("1100x650")
root.resizable(False, False)

login_frame = tk.Frame(root, width=1100, height=650)
login_frame.place(x=0, y=0, relwidth=1, relheight=1)

canvas = tk.Canvas(login_frame, width=1100, height=650, highlightthickness=0)
canvas.pack(fill="both", expand=True)

try:
    img_raw  = Image.open(IMAGE_PATH).resize((1100, 650), Image.LANCZOS)
    bg_photo = ImageTk.PhotoImage(img_raw)
    canvas.create_image(0, 0, anchor="nw", image=bg_photo)
except Exception as e:
    canvas.configure(bg="#1a1a2e")
    canvas.create_text(550, 325, text=f"[Image not found: {e}]", fill="white", font=("Georgia", 12))

PANEL_W, PANEL_H = 320, 420
PANEL_X = 1100 - PANEL_W - 40
PANEL_Y = (650 - PANEL_H) // 2
canvas.create_rectangle(PANEL_X, PANEL_Y, PANEL_X+PANEL_W, PANEL_Y+PANEL_H,
                        fill="#000000", stipple="gray50", outline="#f5c518", width=2)

panel = tk.Frame(login_frame, bg="#000000", bd=0)
panel.place(x=PANEL_X+1, y=PANEL_Y+1, width=PANEL_W-2, height=PANEL_H-2)

tk.Label(panel, text="CRIME ANALYTICS", font=("Georgia", 15, "bold"), bg="#000000", fg="#ffffff").pack(pady=(28,0))
tk.Label(panel, text="DASHBOARD", font=("Georgia", 11), bg="#000000", fg="#aaaaaa").pack()
tk.Frame(panel, bg="#f5c518", height=1).pack(fill="x", padx=30, pady=12)

tk.Label(panel, text="Username", font=("Georgia", 10), bg="#000000", fg="#cccccc").pack(anchor="w", padx=30)
username_var = tk.StringVar()
tk.Entry(panel, textvariable=username_var, font=("Georgia", 11),
         bg="#1a1a1a", fg="white", insertbackground="white", relief="flat", bd=0).pack(fill="x", padx=30, ipady=6)
tk.Frame(panel, bg="#444444", height=1).pack(fill="x", padx=30, pady=(2,12))

tk.Label(panel, text="Password", font=("Georgia", 10), bg="#000000", fg="#cccccc").pack(anchor="w", padx=30)
password_var = tk.StringVar()
tk.Entry(panel, textvariable=password_var, show="*", font=("Georgia", 11),
         bg="#1a1a1a", fg="white", insertbackground="white", relief="flat", bd=0).pack(fill="x", padx=30, ipady=6)
tk.Frame(panel, bg="#444444", height=1).pack(fill="x", padx=30, pady=(2,20))

canvas.create_text(550, 632, text="National Crime Records Bureau  |  India Crime Analytics Platform",
                   fill="#2d2929", font=("Georgia", 17))

BG   = "#1B0837"
FG   = "#F8F5F5"
FONT = ("Georgia", 10)
BTN  = {"fg": "black", "bg": "#d3d0ee", "font": ("Georgia", 10, "bold"),
        "relief": "raised", "padx": 10, "pady": 3,
        "activeforeground": "black", "activebackground": "#b6a5d7"}

def build_dashboard(dash_frame):

    frame_header = tk.Frame(dash_frame, bg=BG)
    frame_header.pack(pady=(10, 4))
    try:
        bp = build_banner(700, 110)
        bl = tk.Label(frame_header, image=bp, bg=BG)
        bl.image = bp
        bl.pack()
    except Exception:
        tk.Label(frame_header, text="[Banner unavailable]", fg=FG, bg=BG).pack()

    frame_top = tk.Frame(dash_frame, bg=BG, relief="groove", bd=1)
    frame_top.pack(fill="x", padx=12, pady=6)

    def lbl(p, t):
        return tk.Label(p, text=t, fg=FG, bg=BG, font=FONT)

    lbl(frame_top, "Category:").grid(row=0, column=0, padx=6, pady=6, sticky="e")
    cat_var = tk.StringVar(value="All")
    ttk.Combobox(frame_top, textvariable=cat_var, values=crime_categories, width=28).grid(row=0, column=1, padx=4)

    lbl(frame_top, "Crime Type:").grid(row=0, column=2, padx=6, sticky="e")
    type_var = tk.StringVar(value="All")
    ttk.Combobox(frame_top, textvariable=type_var, values=crime_types, width=38).grid(row=0, column=3, padx=4)

    lbl(frame_top, "Month:").grid(row=0, column=4, padx=6, sticky="e")
    month_var = tk.StringVar(value="All")
    ttk.Combobox(frame_top, textvariable=month_var,
                 values=["All", "November", "December"], width=12).grid(row=0, column=5, padx=4)

    frame_chart = tk.Frame(dash_frame, bg=BG, height=400)
    frame_chart.pack(fill="x", padx=12, pady=2)
    frame_chart.pack_propagate(False)

    def _render(fig):
        for w in frame_chart.winfo_children():
            w.destroy()
        c = FigureCanvasTkAgg(fig, master=frame_chart)
        c.draw()
        c.get_tk_widget().pack(fill="both", expand=True)
        plt.close(fig)

    def show_chart():
        filtered = df.copy()
        cat, ctype, month = cat_var.get(), type_var.get(), month_var.get()
        if cat != "All" and "Category" in filtered.columns:
            filtered = filtered[filtered["Category"] == cat]
        if ctype != "All":
            filtered = filtered[filtered["Crime Type"] == ctype]
        if month != "All":
            filtered = filtered[filtered["Month"] == month]
        if filtered.empty:
            messagebox.showinfo("No Data", "No data for the selected filters.")
            return
        data = filtered.groupby("Crime Type")["Cases"].sum().sort_values(ascending=False).head(15)
        fig, ax = plt.subplots(figsize=(10, 4))
        ax.bar(range(len(data)), data.values, color="#2c3e7a", edgecolor="white")
        ax.set_xticks(range(len(data)))
        ax.set_xticklabels([t[:30]+"..." if len(t)>30 else t for t in data.index],
                           rotation=45, ha="right", fontsize=8, color="black")
        ax.set_ylabel("Cases", color="black")
        parts = [x for x in [cat, ctype, month] if x != "All"]
        ax.set_title("Top 15 Crimes" + (" - "+" | ".join(parts) if parts else ""), color="black", fontweight="bold")
        plt.tight_layout()
        _render(fig)

    def show_comparison():
        filtered = df.copy()
        cat = cat_var.get()
        if cat != "All" and "Category" in filtered.columns:
            filtered = filtered[filtered["Category"] == cat]
        pivot = filtered.groupby(["Crime Type", "Month"])["Cases"].sum().unstack(fill_value=0)
        pivot["Total"] = pivot.sum(axis=1)
        pivot = pivot.sort_values("Total", ascending=False).head(10).drop(columns="Total")
        if pivot.empty:
            messagebox.showinfo("No Data", "Not enough data.")
            return
        fig, ax = plt.subplots(figsize=(10, 4))
        pivot.plot(kind="bar", ax=ax, color=["#2c3e7a", "#c0392b"], edgecolor="white")
        ax.set_title("November vs December - Top 10 Crimes", color="black", fontweight="bold")
        ax.set_ylabel("Cases", color="black")
        ax.set_xticklabels([t[:25]+"..." if len(t)>25 else t for t in pivot.index],
                           rotation=45, ha="right", fontsize=8, color="black")
        plt.tight_layout()
        _render(fig)

    tk.Button(frame_top, text="Show Chart",  command=show_chart,      **BTN).grid(row=0, column=6, padx=8)
    tk.Button(frame_top, text="Nov vs Dec",  command=show_comparison, **BTN).grid(row=0, column=7, padx=4)

    frame_ins = tk.Frame(dash_frame, bg=BG)
    frame_ins.pack(fill="x", padx=12, pady=4)
    tk.Label(frame_ins, text="Insights", font=("Georgia", 12, "bold"), fg=FG, bg=BG).pack(anchor="w")
    insight_box = tk.Text(frame_ins, height=8, width=90, font=("Courier", 11),
                          bg="#F9F8FB", fg="black", insertbackground="black")
    insight_box.pack()

    def generate_insights():
        insight_box.delete("1.0", tk.END)
        try:
            nov  = df[df["Month"] == "November"]["Cases"].sum()
            dec  = df[df["Month"] == "December"]["Cases"].sum()
            diff = int(dec - nov)
            insight_box.insert(tk.END, f"  November total cases   : {int(nov):>10,}\n")
            insight_box.insert(tk.END, f"  December total cases   : {int(dec):>10,}\n")
            arrow = "INCREASED" if diff > 0 else "DECREASED"
            insight_box.insert(tk.END, f"  Crime {arrow} in Dec  : {abs(diff):>10,}\n\n")
            top_crime = df.groupby("Crime Type")["Cases"].sum().idxmax()
            top_val   = int(df.groupby("Crime Type")["Cases"].sum().max())
            insight_box.insert(tk.END, f"  Most reported crime    : {top_crime[:60]} ({top_val:,} cases)\n")
            if "Category" in df.columns:
                top_cat = df.groupby("Category")["Cases"].sum().idxmax()
                insight_box.insert(tk.END, f"  Highest category       : {top_cat.strip()}\n")
            pivot = df.groupby(["Crime Type", "Month"])["Cases"].sum().unstack(fill_value=0)
            if "November" in pivot.columns and "December" in pivot.columns:
                pivot["Change"] = pivot["December"] - pivot["November"]
                insight_box.insert(tk.END,
                    f"  Biggest increase       : {pivot['Change'].idxmax()[:55]} (+{int(pivot['Change'].max()):,})\n")
                insight_box.insert(tk.END,
                    f"  Biggest decrease       : {pivot['Change'].idxmin()[:55]} ({int(pivot['Change'].min()):,})\n")
        except Exception as e:
            insight_box.insert(tk.END, f"Error: {e}\n")

    tk.Button(dash_frame, text="Generate Insights", command=generate_insights, **BTN).pack(pady=6)

def do_login():
    user = username_var.get().strip()
    pwd  = password_var.get().strip()
    if not user or not pwd:
        messagebox.showwarning("Missing Fields", "Please enter username and password.")
        return
    if user == "admin" and pwd == "admin123":
        login_frame.place_forget()
        root.title("Crime Analytics Dashboard")
        root.geometry("1020x780")
        root.resizable(True, True)

        container = tk.Frame(root, bg=BG)
        container.place(x=0, y=0, relwidth=1, relheight=1)

        canvas_scroll = tk.Canvas(container, bg=BG, highlightthickness=0)
        scrollbar = ttk.Scrollbar(container, orient="vertical", command=canvas_scroll.yview)
        canvas_scroll.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        canvas_scroll.pack(side="left", fill="both", expand=True)

        inner_frame = tk.Frame(canvas_scroll, bg=BG)
        win_id = canvas_scroll.create_window((0, 0), window=inner_frame, anchor="nw")

        def on_inner_configure(e):
            canvas_scroll.configure(scrollregion=canvas_scroll.bbox("all"))
        inner_frame.bind("<Configure>", on_inner_configure)

        def on_canvas_resize(e):
            canvas_scroll.itemconfig(win_id, width=e.width)
        canvas_scroll.bind("<Configure>", on_canvas_resize)

        def on_mousewheel(e):
            canvas_scroll.yview_scroll(int(-1 * (e.delta / 120)), "units")
        canvas_scroll.bind_all("<MouseWheel>", on_mousewheel)
        canvas_scroll.bind_all("<Button-4>", lambda e: canvas_scroll.yview_scroll(-1, "units"))
        canvas_scroll.bind_all("<Button-5>", lambda e: canvas_scroll.yview_scroll( 1, "units"))

        build_dashboard(inner_frame)
    else:
        messagebox.showerror("Login Failed", "Invalid credentials.\n\nHint: admin / admin123")


root.bind("<Return>", lambda e: do_login())

login_btn = tk.Button(panel, text="LOGIN", command=do_login,
                      font=("Georgia", 12, "bold"), bg="#000000", fg="#ffffff",
                      activebackground="#222222", activeforeground="#f5c518",
                      relief="solid", bd=1, cursor="hand2", padx=20, pady=8)
login_btn.pack(fill="x", padx=30)
login_btn.bind("<Enter>", lambda e: login_btn.config(bg="#1a1a1a", fg="#f5c518"))
login_btn.bind("<Leave>", lambda e: login_btn.config(bg="#000000", fg="#ffffff"))

tk.Label(panel, text="admin / admin123  (default)",
         font=("Georgia", 8), bg="#000000", fg="#555555").pack(pady=(10, 0))

root.mainloop()