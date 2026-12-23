
import tkinter as tk
from tkinter import messagebox
import json

root = tk.Tk()
root.title("My To-Do List")
root.geometry("750x700")
root.configure(bg="#EAF2F8")
root.resizable(False, False)

heading = tk.Label(
    root,
    text="MY TO-DO LIST",
    font=("Arial", 26, "bold"),
    bg="#EAF2F8",
    fg="#1A365D"
)
heading.pack(pady=(25, 5))

subtitle = tk.Label(
    root,
    text="Plan Your Day. Prioritize Your Goals. Get Things Done.",
    font=("Arial", 12, "bold"),
    bg="#EAF2F8",
    fg="#475569"
)
subtitle.pack(pady=(0, 20))

main_frame = tk.Frame(
    root,
    bg="white",
    padx=25,
    pady=25
)
main_frame.pack(
    padx=50,
    pady=(0, 20),
    fill="both",
    expand=True
)

instruction = tk.Label(
    main_frame,
    text="What's on your agenda today?",
    font=("Arial", 14, "bold"),
    bg="white",
    fg="#334155"
)
instruction.pack(pady=(5, 20))

input_frame = tk.Frame(
    main_frame,
    bg="white"
)
input_frame.pack(
    fill="x",
    pady=10
)

task_entry = tk.Entry(
    input_frame,
    font=("Arial", 13),
    relief="solid",
    bd=1
)
task_entry.pack(
    side="left",
    fill="x",
    expand=True,
    ipady=8,
    padx=(0, 10)
)

def add_task():
    task = task_entry.get().strip()
    if task == "":
        messagebox.showwarning(
            "Empty Task",
            "Please enter a task first!"
        )
        return

    task_list.insert(tk.END, task)
    task_entry.delete(0, tk.END)

    save_tasks()

add_button = tk.Button(
    input_frame,
    text="Add Task",
    font=("Arial", 11, "bold"),
    bg="#2563EB",
    fg="white",
    activebackground="#1D4ED8",
    activeforeground="white",
    relief="flat",
    padx=15,
    pady=8,
    cursor="hand2",
    command=add_task
)
add_button.pack(side="left")

editing_index = None

def add_task():
    task = task_entry.get().strip()
    if task == "":
        messagebox.showwarning(
            "Empty Task",
            "Please enter a task first!"
        )
        return

    task_list.insert(tk.END, task)
    task_entry.delete(0, tk.END)

    save_tasks()

def delete_task():
    global editing_index
    selected_task = task_list.curselection()
    if not selected_task:
        messagebox.showwarning(
            "No Selection",
            "Please select a task to delete!"
        )
        return

    deleted_index = selected_task[0]

    task_list.delete(deleted_index)

    save_tasks()
    if editing_index == deleted_index:

        editing_index = None
        task_entry.delete(0, tk.END)

    elif editing_index is not None and deleted_index < editing_index:

        editing_index -= 1

def select_task():
    global editing_index
    selected_task = task_list.curselection()
    if not selected_task:
        messagebox.showwarning(
            "No Selection",
            "Please select a task to update!"
        )
        return

    editing_index = selected_task[0]

    task = task_list.get(editing_index)

    task_entry.delete(0, tk.END)
    task_entry.insert(0, task)

def save_changes():
    global editing_index
    if editing_index is None:
        messagebox.showwarning(
            "No Task",
            "Please select a task to update first!"
        )
        return

    new_task = task_entry.get().strip()

    if new_task == "":
        messagebox.showwarning(
            "Empty Task",
            "Task cannot be empty!"
        )
        return

    task_list.delete(editing_index)
    task_list.insert(editing_index, new_task)

    save_tasks()

    task_entry.delete(0, tk.END)
    editing_index = None

    messagebox.showinfo(
        "Success",
        "Task updated successfully!"
    )

def mark_completed():

    selected_task = task_list.curselection()

    if not selected_task:
        messagebox.showwarning(
            "No Selection",
            "Please select a task first!"
        )
        return

    task_index = selected_task[0]

    task = task_list.get(task_index)

    if task.startswith("✓ "):
        task = task[2:]
    else:
        task = "✓ " + task

    task_list.delete(task_index)
    task_list.insert(task_index, task)

    save_tasks()

def save_tasks():

    tasks = task_list.get(0, tk.END)

    with open("tasks.json", "w") as file:
        json.dump(tasks, file, indent=4)

def load_tasks():
    try:
        with open("tasks.json", "r") as file:
            tasks = json.load(file)

        for task in tasks:
            task_list.insert(tk.END, task)

    except FileNotFoundError:
        pass

    except json.JSONDecodeError:

        messagebox.showwarning(
            "File Error",
            "Unable to read tasks.json!"
        )
list_heading = tk.Label(
    main_frame,
    text="YOUR TASK BOARD",
    font=("Arial", 12, "bold"),
    bg="white",
    fg="#1A365D"
)
list_heading.pack(
    anchor="w",
    pady=(20, 10)
)

task_list = tk.Listbox(
    main_frame,
    font=("Arial", 12),
    width=55,
    height=10,
    bg="#F8FAFC",
    fg="#222222",
    selectbackground="#2563EB",
    selectforeground="white",
    relief="flat",
    bd=0,
    activestyle="none"
)
task_list.pack(
    fill="both",
    expand=True
)

button_frame = tk.Frame(
    main_frame,
    bg="white"
)
button_frame.pack(pady=15)

update_button = tk.Button(
    button_frame,
    text="Update Task",
    font=("Arial", 10, "bold"),
    bg="#F59E0B",
    fg="white",
    padx=15,
    pady=7,
    relief="flat",
    cursor="hand2",
    command=select_task
)
update_button.pack(side="left", padx=5)


delete_button = tk.Button(
    button_frame,
    text="Delete Task",
    font=("Arial", 10, "bold"),
    bg="#DC2626",
    fg="white",
    padx=15,
    pady=7,
    relief="flat",
    cursor="hand2",
    command=delete_task
)
delete_button.pack(side="left", padx=5)


save_button = tk.Button(
    button_frame,
    text="Save Changes",
    font=("Arial", 10, "bold"),
    bg="#16A34A",
    fg="white",
    padx=15,
    pady=7,
    relief="flat",
    cursor="hand2",
    command=save_changes
)
save_button.pack(side="left", padx=5)

completed_button = tk.Button(
    button_frame,
    text="Mark Completed",
    font=("Arial", 10, "bold"),
    bg="#0D9488",
    fg="white",
    padx=15,
    pady=7,
    relief="flat",
    cursor="hand2",
    command=mark_completed
)
completed_button.pack(side="left", padx=5)
load_tasks()
task_entry.bind(
    "<Return>",
    lambda event: add_task()
)
root.mainloop()
