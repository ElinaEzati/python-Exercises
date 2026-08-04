# -*- coding: utf-8 -*-
"""
Created on Tue Aug  4 10:34:06 2026

@author: ezati
"""

import tkinter as tk
from tkinter import messagebox, ttk
import os

DATA_FILE='tasks.txt'



def add_task():
    task=entry_task.get()
    if task:
        listbox.insert(tk.END, task)
        entry_task.delete(0,tk.END)
        
def delet_task():
    seleted=listbox.curselection()
    if seleted:
        listbox.delete(seleted)
        
def delet_all():
    listbox.delete(0,tk.END)
    
def save_tasks():
    tasks = listbox.get(0,tk.END)
    with open(DATA_FILE,'w',encoding='utf-8') as f:
        for task in tasks:
            f.write(task+"\n")

def load_tesks():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE,'r' , encoding='utf-8') as f:
            for line in f:
                task= line.strip()
                if task:
                    listbox.insert(tk.END, task)
#ساخت پنچره اصلی

root=tk.Tk()
root.geometry("500x550")
root.resizable(False,False)

#بخش بالایی

from_top=tk.Frame(root)
from_top.pack(pady=15)

tk.Label(from_top,text="وظیفه جدید").pack(side=tk.LEFT,padx=5)
entry_task=tk.Entry(from_top,width=35)
entry_task.pack(side=tk.LEFT,padx=5)
btn_add = tk.Button(from_top, text="افزودن", bg="#4CAF50", fg="white",command=add_task)
btn_add.pack(side=tk.LEFT,padx=5)

#بخش میانی

frame_middle=tk.Frame(root)
frame_middle.pack(fill=tk.BOTH, expand=True, padx=15, pady=5)

listbox=tk.Listbox(frame_middle,height=15,selectforeground="#a6a6a6")
listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

scrollbor=tk.Scrollbar(frame_middle,orient=tk.VERTICAL,command=listbox.yview)
scrollbor.pack(side=tk.RIGHT, fill=tk.Y)
listbox.config(yscrollcommand=scrollbor.set)

#بخش پایینی

frame_button=tk.Frame(root)
frame_button.pack(pady=15)

btn_delet=tk.Button(frame_button,text="حذف انتخاب شده",bg="#f44336",fg="white",width=18,command= delet_task)
btn_delet.pack(side=tk.LEFT,padx=10)

btn_clear=tk.Button(frame_button,text="حذف همه",bg="#ff9800",fg="white",width=18,command=delet_all)
btn_clear.pack(side=tk.LEFT,padx=10)

load_tesks()

root.protocol('WM_DELETE_WINDOW', lambda:(save_tasks(),root.destroy()))

root.mainloop()