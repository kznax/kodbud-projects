import tkinter as tk
from tkinter import messagebox
import requests
import json

FAV_FILE = "favorites.json"
favorites = []
try: favorites = json.load(open(FAV_FILE))
except: favorites = []

def save_favs():
    json.dump(favorites, open(FAV_FILE, "w"), indent=2)

def search():
    q = entry.get().strip()
    if not q or len(q) > 39 or not all(c.isalnum() or c == '-' for c in q):
        messagebox.showerror("Error", "Invalid: a-z, 0-9, -, max 39 chars")
        return
    for w in res_frame.winfo_children(): w.destroy()
    try:
        data = requests.get(f"https://api.github.com/search/users?q={q}&per_page=10", timeout=10).json()
        for u in data.get("items", []):
            login = u["login"]
            f = tk.Frame(res_frame)
            f.pack(fill="x", pady=2)
            tk.Label(f, text=f"@{login}").pack(side="left")
            tk.Button(f, text="+", command=lambda l=login: add_fav(l)).pack(side="right")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def add_fav(login):
    if login not in favorites:
        favorites.append(login)
        fav_list.insert("end", f"@{login}")
        save_favs()

def remove_fav():
    sel = fav_list.curselection()
    if not sel: return
    login = fav_list.get(sel[0]).replace("@", "")
    favorites.remove(login)
    fav_list.delete(sel[0])
    save_favs()

root = tk.Tk()
root.title("GitHub Search")
root.geometry("400x450")

entry = tk.Entry(root, width=40)
entry.pack(pady=10)
entry.bind("<Return>", lambda e: search())

tk.Button(root, text="Search", command=search).pack()

tk.Label(root, text="Results:").pack(pady=5)
res_frame = tk.Frame(root)
res_frame.pack(fill="both", expand=True, padx=10)

tk.Label(root, text="Favorites:").pack(pady=5)
fav_list = tk.Listbox(root, width=35, height=8)
fav_list.pack()

tk.Button(root, text="Remove", command=remove_fav).pack(pady=5)

for f in favorites: fav_list.insert("end", f"@{f}")
root.mainloop()
