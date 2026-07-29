import tkinter as tk
from tkinter import messagebox, ttk

from auth import login_user
from department import get_all_departments, add_department
from employee import (
    get_all_employees,
    add_employee,
    update_employee,
    delete_employee,
    search_employees,
    get_salary_summary
)

def handle_login():
    username = entry_username.get().strip()
    password = entry_password.get().strip()

    if username == "" or password == "":
        messagebox.showerror("Error", "Please enter both username and password")
        return

    user = login_user(username, password)

    if user:
        user_id, uname, role = user
        messagebox.showinfo("Login Success", f"Welcome {uname} ({role})")
        root.destroy()
        open_dashboard(uname, role)
    else:
        messagebox.showerror("Login Failed", "Invalid username or password")

def open_department_window(parent):
    dept_win = tk.Toplevel(parent)
    dept_win.title("Departments")
    dept_win.geometry("500x380")
    dept_win.config(bg="white")

    tk.Label(
        dept_win,
        text="Department Management",
        font=("Arial", 14, "bold"),
        bg="white",
        fg="#333333"
    ).pack(pady=10)

    tk.Label(
        dept_win,
        text="Department Name:",
        font=("Arial", 11),
        bg="white"
    ).pack(pady=5)

    dept_name_var = tk.StringVar()
    entry_dept_name = tk.Entry(
        dept_win,
        textvariable=dept_name_var,
        font=("Arial", 11),
        width=25
    )
    entry_dept_name.pack(pady=5)

    cols = ("ID", "Department Name")
    dept_tree = ttk.Treeview(dept_win, columns=cols, show="headings", height=10)
    for col in cols:
        dept_tree.heading(col, text=col)
        dept_tree.column(col, width=200)
    dept_tree.pack(pady=10, fill="both", expand=True, padx=10)

    def refresh_dept_list():
        for row in dept_tree.get_children():
            dept_tree.delete(row)
        rows = get_all_departments()
        for r in rows:
            dept_tree.insert("", "end", values=r)

    def handle_add_dept():
        name = dept_name_var.get().strip()
        if name == "":
            messagebox.showerror("Error", "Department name cannot be empty")
            return
        try:
            add_department(name)
            messagebox.showinfo("Success", "Department added successfully")
            dept_name_var.set("")
            refresh_dept_list()
        except Exception as e:
            messagebox.showerror("Error", f"Could not add department:\n{e}")

    tk.Button(
        dept_win,
        text="Add Department",
        font=("Arial", 11, "bold"),
        bg="#1976D2",
        fg="white",
        command=handle_add_dept
    ).pack(pady=10)

    refresh_dept_list()

def open_employee_window(parent):
    emp_win = tk.Toplevel(parent)
    emp_win.title("Employees")
    emp_win.geometry("1000x600")
    emp_win.config(bg="white")

    selected_emp_id = tk.IntVar(value=0)

    tk.Label(
        emp_win,
        text="Employee Management",
        font=("Arial", 15, "bold"),
        bg="white",
        fg="#333333"
    ).pack(pady=10)

    form_frame = tk.Frame(emp_win, bg="white", bd=1, relief="solid")
    form_frame.pack(side="top", fill="x", padx=10, pady=10)

    tk.Label(form_frame, text="Employee Code:", font=("Arial", 10), bg="white").grid(row=0, column=0, padx=8, pady=8, sticky="w")
    tk.Label(form_frame, text="Name:", font=("Arial", 10), bg="white").grid(row=0, column=2, padx=8, pady=8, sticky="w")
    tk.Label(form_frame, text="Designation:", font=("Arial", 10), bg="white").grid(row=1, column=0, padx=8, pady=8, sticky="w")
    tk.Label(form_frame, text="Salary:", font=("Arial", 10), bg="white").grid(row=1, column=2, padx=8, pady=8, sticky="w")
    tk.Label(form_frame, text="Department:", font=("Arial", 10), bg="white").grid(row=2, column=0, padx=8, pady=8, sticky="w")

    emp_code_var = tk.StringVar()
    emp_name_var = tk.StringVar()
    designation_var = tk.StringVar()
    salary_var = tk.StringVar()
    dept_var = tk.StringVar()
    search_var = tk.StringVar()

    entry_emp_code = tk.Entry(form_frame, textvariable=emp_code_var, font=("Arial", 10), width=22)
    entry_emp_name = tk.Entry(form_frame, textvariable=emp_name_var, font=("Arial", 10), width=22)
    entry_designation = tk.Entry(form_frame, textvariable=designation_var, font=("Arial", 10), width=22)
    entry_salary = tk.Entry(form_frame, textvariable=salary_var, font=("Arial", 10), width=22)

    entry_emp_code.grid(row=0, column=1, padx=8, pady=8)
    entry_emp_name.grid(row=0, column=3, padx=8, pady=8)
    entry_designation.grid(row=1, column=1, padx=8, pady=8)
    entry_salary.grid(row=1, column=3, padx=8, pady=8)

    dept_combo = ttk.Combobox(form_frame, textvariable=dept_var, font=("Arial", 10), width=20, state="readonly")
    dept_combo.grid(row=2, column=1, padx=8, pady=8)

    def load_departments():
        rows = get_all_departments()
        names = [d[1] for d in rows]
        dept_combo["values"] = names
        if names:
            dept_combo.current(0)
        return rows

    dept_rows = load_departments()

    def get_selected_dept_id():
        dept_name = dept_var.get().strip()
        for d in dept_rows:
            if d[1] == dept_name:
                return d[0]
        return None

    def clear_form():
        selected_emp_id.set(0)
        emp_code_var.set("")
        emp_name_var.set("")
        designation_var.set("")
        salary_var.set("")
        if dept_combo["values"]:
            dept_combo.current(0)

    tk.Button(
        form_frame,
        text="Add Employee",
        font=("Arial", 10, "bold"),
        bg="#388E3C",
        fg="white",
        width=14,
        command=lambda: handle_add_employee()
    ).grid(row=2, column=3, padx=8, pady=8, sticky="w")

    tk.Button(
        form_frame,
        text="Update",
        font=("Arial", 10, "bold"),
        bg="#FFA000",
        fg="white",
        width=12,
        command=lambda: handle_update_employee()
    ).grid(row=3, column=1, padx=8, pady=8, sticky="w")

    tk.Button(
        form_frame,
        text="Delete",
        font=("Arial", 10, "bold"),
        bg="#D32F2F",
        fg="white",
        width=12,
        command=lambda: handle_delete_employee()
    ).grid(row=3, column=2, padx=8, pady=8, sticky="w")

    tk.Button(
        form_frame,
        text="Clear",
        font=("Arial", 10, "bold"),
        bg="#757575",
        fg="white",
        width=12,
        command=clear_form
    ).grid(row=3, column=3, padx=8, pady=8, sticky="w")

    search_frame = tk.Frame(emp_win, bg="white")
    search_frame.pack(fill="x", padx=10, pady=5)

    tk.Label(
        search_frame,
        text="Search by Code/Name:",
        font=("Arial", 10),
        bg="white"
    ).pack(side="left", padx=5)

    entry_search = tk.Entry(search_frame, textvariable=search_var, font=("Arial", 10), width=25)
    entry_search.pack(side="left", padx=5)

    cols = ("ID", "Code", "Name", "Department", "Designation", "Salary")
    emp_tree = ttk.Treeview(emp_win, columns=cols, show="headings")
    for col in cols:
        emp_tree.heading(col, text=col)
        if col == "ID":
            emp_tree.column(col, width=60)
        elif col == "Salary":
            emp_tree.column(col, width=100)
        else:
            emp_tree.column(col, width=150)

    emp_tree.pack(fill="both", expand=True, padx=10, pady=10)

    summary_frame = tk.Frame(emp_win, bg="white")
    summary_frame.pack(fill="x", padx=10, pady=5)

    lbl_count = tk.Label(summary_frame, text="Employees: 0", font=("Arial", 10, "bold"), bg="white")
    lbl_total = tk.Label(summary_frame, text="Total Salary: 0.00", font=("Arial", 10, "bold"), bg="white")
    lbl_avg = tk.Label(summary_frame, text="Average Salary: 0.00", font=("Arial", 10, "bold"), bg="white")

    lbl_count.pack(side="left", padx=10)
    lbl_total.pack(side="left", padx=20)
    lbl_avg.pack(side="left", padx=20)

    def refresh_summary():
        count, total, avg = get_salary_summary()
        lbl_count.config(text=f"Employees: {count}")
        lbl_total.config(text=f"Total Salary: {float(total):.2f}")
        lbl_avg.config(text=f"Average Salary: {float(avg):.2f}")

    def refresh_emp_list():
        for row in emp_tree.get_children():
            emp_tree.delete(row)
        rows = get_all_employees()
        for r in rows:
            emp_tree.insert("", "end", values=r)
        refresh_summary()

    def handle_search():
        keyword = search_var.get().strip()
        for row in emp_tree.get_children():
            emp_tree.delete(row)

        rows = get_all_employees() if keyword == "" else search_employees(keyword)
        for r in rows:
            emp_tree.insert("", "end", values=r)

    def on_row_select(event):
        selected = emp_tree.focus()
        if not selected:
            return

        values = emp_tree.item(selected, "values")
        if not values:
            return

        selected_emp_id.set(int(values[0]))
        emp_code_var.set(values[1])
        emp_name_var.set(values[2])
        dept_var.set(values[3] if values[3] else "")
        designation_var.set(values[4])
        salary_var.set(str(values[5]))

    def handle_add_employee():
        code = emp_code_var.get().strip()
        name = emp_name_var.get().strip()
        desg = designation_var.get().strip()
        salary_text = salary_var.get().strip()
        dept_id = get_selected_dept_id()

        if code == "" or name == "" or desg == "" or salary_text == "":
            messagebox.showerror("Error", "All fields are required")
            return

        if dept_id is None:
            messagebox.showerror("Error", "Please select a valid department")
            return

        try:
            salary = float(salary_text)
        except ValueError:
            messagebox.showerror("Error", "Salary must be numeric")
            return

        try:
            add_employee(code, name, desg, salary, dept_id)
            messagebox.showinfo("Success", "Employee added successfully")
            clear_form()
            refresh_emp_list()
        except Exception as e:
            messagebox.showerror("Error", f"Could not add employee:\n{e}")

    def handle_update_employee():
        emp_id = selected_emp_id.get()

        if emp_id == 0:
            messagebox.showerror("Error", "Please select an employee from the table")
            return

        code = emp_code_var.get().strip()
        name = emp_name_var.get().strip()
        desg = designation_var.get().strip()
        salary_text = salary_var.get().strip()
        dept_id = get_selected_dept_id()

        if code == "" or name == "" or desg == "" or salary_text == "":
            messagebox.showerror("Error", "All fields are required")
            return

        if dept_id is None:
            messagebox.showerror("Error", "Please select a valid department")
            return

        try:
            salary = float(salary_text)
        except ValueError:
            messagebox.showerror("Error", "Salary must be numeric")
            return

        try:
            update_employee(emp_id, code, name, desg, salary, dept_id)
            messagebox.showinfo("Success", "Employee updated successfully")
            clear_form()
            refresh_emp_list()
        except Exception as e:
            messagebox.showerror("Error", f"Could not update employee:\n{e}")

    def handle_delete_employee():
        emp_id = selected_emp_id.get()

        if emp_id == 0:
            messagebox.showerror("Error", "Please select an employee from the table")
            return

        confirm = messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this employee?")
        if not confirm:
            return

        try:
            delete_employee(emp_id)
            messagebox.showinfo("Deleted", "Employee deleted successfully")
            clear_form()
            refresh_emp_list()
        except Exception as e:
            messagebox.showerror("Error", f"Could not delete employee:\n{e}")

    tk.Button(
        search_frame,
        text="Search",
        font=("Arial", 10, "bold"),
        bg="#1976D2",
        fg="white",
        width=10,
        command=handle_search
    ).pack(side="left", padx=5)

    tk.Button(
        search_frame,
        text="Reset",
        font=("Arial", 10, "bold"),
        bg="#757575",
        fg="white",
        width=10,
        command=lambda: [search_var.set(""), refresh_emp_list()]
    ).pack(side="left", padx=5)

    emp_tree.bind("<<TreeviewSelect>>", on_row_select)

    refresh_emp_list()

def open_dashboard(username, role):
    dashboard = tk.Tk()
    dashboard.title("Employee Management System - Dashboard")
    dashboard.geometry("650x420")
    dashboard.config(bg="white")

    tk.Label(
        dashboard,
        text="Employee Management System",
        font=("Arial", 20, "bold"),
        bg="white",
        fg="#333333"
    ).pack(pady=20)

    tk.Label(
        dashboard,
        text=f"Logged in as: {username} ({role})",
        font=("Arial", 11),
        bg="white",
        fg="#666666"
    ).pack(pady=5)

    btn_frame = tk.Frame(dashboard, bg="white")
    btn_frame.pack(pady=40)

    tk.Button(
        btn_frame,
        text="Departments",
        font=("Arial", 11, "bold"),
        bg="#1976D2",
        fg="white",
        width=16,
        height=2,
        command=lambda: open_department_window(dashboard)
    ).grid(row=0, column=0, padx=15, pady=10)

    tk.Button(
        btn_frame,
        text="Employees",
        font=("Arial", 11, "bold"),
        bg="#388E3C",
        fg="white",
        width=16,
        height=2,
        command=lambda: open_employee_window(dashboard)
    ).grid(row=0, column=1, padx=15, pady=10)

    tk.Button(
        btn_frame,
        text="Exit",
        font=("Arial", 11, "bold"),
        bg="#D32F2F",
        fg="white",
        width=16,
        height=2,
        command=dashboard.destroy
    ).grid(row=1, column=0, columnspan=2, pady=20)

    dashboard.mainloop()

root = tk.Tk()
root.title("Login - Employee Management System")
root.geometry("420x280")
root.config(bg="white")

tk.Label(
    root,
    text="Login",
    font=("Arial", 18, "bold"),
    bg="white",
    fg="#333333"
).pack(pady=20)

frame_login = tk.Frame(root, bg="white")
frame_login.pack(pady=10)

tk.Label(
    frame_login,
    text="Username:",
    font=("Arial", 11),
    bg="white"
).grid(row=0, column=0, padx=8, pady=8, sticky="e")

tk.Label(
    frame_login,
    text="Password:",
    font=("Arial", 11),
    bg="white"
).grid(row=1, column=0, padx=8, pady=8, sticky="e")

entry_username = tk.Entry(frame_login, font=("Arial", 11), width=22)
entry_password = tk.Entry(frame_login, font=("Arial", 11), width=22, show="*")

entry_username.grid(row=0, column=1, padx=8, pady=8)
entry_password.grid(row=1, column=1, padx=8, pady=8)

tk.Button(
    root,
    text="Login",
    font=("Arial", 11, "bold"),
    bg="#1976D2",
    fg="white",
    width=12,
    command=handle_login
).pack(pady=20)

root.mainloop()