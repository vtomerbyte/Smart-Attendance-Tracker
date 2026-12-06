"""
Smart Attendance Tracker
------------------------
A simple, beginner-friendly desktop GUI application built with Python and Tkinter
to manage students, mark daily attendance, view records by date, track dashboard
statistics, and export attendance reports as CSV files.

Uses only Python's built-in libraries: tkinter, csv, os, and datetime.
"""

import csv
import os
from datetime import date, datetime
import tkinter as tk
from tkinter import filedialog, messagebox, ttk


# Resolve data file paths relative to this script's folder so the app always
# finds students.csv and attendance.csv regardless of the working directory.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STUDENTS_FILE = os.path.join(BASE_DIR, "students.csv")
ATTENDANCE_FILE = os.path.join(BASE_DIR, "attendance.csv")

STUDENTS_HEADERS = ["Roll Number", "Student Name"]
ATTENDANCE_HEADERS = ["Student Name", "Roll Number", "Date", "Status"]


class SmartAttendanceApp:
    """Main application class for the Smart Attendance Tracker."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Smart Attendance Tracker")
        self.root.geometry("1040x680")
        self.root.minsize(920, 600)
        self.root.configure(bg="#F0F6FF")

        # In-memory data structures synchronized with CSV files
        # students: list of dicts -> {"roll_number": str, "name": str}
        self.students = []
        # attendance: list of dicts -> {"name": str, "roll_number": str, "date": str, "status": str}
        self.attendance_records = []

        # Track today's date in YYYY-MM-DD format
        self.today_str = date.today().strftime("%Y-%m-%d")

        # Ensure CSV files exist, then load existing data
        self.ensure_csv_files()
        self.load_students()
        self.load_attendance()

        # Configure ttk styles and build the GUI layout
        self.configure_styles()
        self.build_ui()

        # Populate tables, date dropdown, and dashboard cards
        self.refresh_student_list()
        self.refresh_date_options()
        self.refresh_attendance_view()

    # ------------------------------------------------------------------
    # CSV Storage Helpers
    # ------------------------------------------------------------------
    def ensure_csv_files(self) -> None:
        """Create students.csv and attendance.csv with headers if missing."""
        if not os.path.exists(STUDENTS_FILE):
            with open(STUDENTS_FILE, mode="w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(STUDENTS_HEADERS)

        if not os.path.exists(ATTENDANCE_FILE):
            with open(ATTENDANCE_FILE, mode="w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(ATTENDANCE_HEADERS)

    def load_students(self) -> None:
        """Read all student records from students.csv."""
        self.students.clear()
        if not os.path.exists(STUDENTS_FILE):
            return

        with open(STUDENTS_FILE, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                roll = (row.get("Roll Number") or "").strip()
                name = (row.get("Student Name") or "").strip()
                if roll and name:
                    self.students.append({"roll_number": roll, "name": name})

    def save_students(self) -> None:
        """Write all student records to students.csv."""
        with open(STUDENTS_FILE, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(STUDENTS_HEADERS)
            for student in self.students:
                writer.writerow([student["roll_number"], student["name"]])

    def load_attendance(self) -> None:
        """Read all attendance records from attendance.csv."""
        self.attendance_records.clear()
        if not os.path.exists(ATTENDANCE_FILE):
            return

        with open(ATTENDANCE_FILE, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                name = (row.get("Student Name") or "").strip()
                roll = (row.get("Roll Number") or "").strip()
                record_date = (row.get("Date") or "").strip()
                status = (row.get("Status") or "").strip()
                if name and roll and record_date and status:
                    self.attendance_records.append(
                        {
                            "name": name,
                            "roll_number": roll,
                            "date": record_date,
                            "status": status,
                        }
                    )

    def save_attendance(self) -> None:
        """Write all attendance records to attendance.csv."""
        with open(ATTENDANCE_FILE, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(ATTENDANCE_HEADERS)
            for record in self.attendance_records:
                writer.writerow(
                    [
                        record["name"],
                        record["roll_number"],
                        record["date"],
                        record["status"],
                    ]
                )

    # ------------------------------------------------------------------
    # GUI Styling & Layout
    # ------------------------------------------------------------------
    def configure_styles(self) -> None:
        """Configure clean light-blue theme styles for ttk widgets."""
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background="#FFFFFF",
            foreground="#1E293B",
            rowheight=28,
            fieldbackground="#FFFFFF",
            font=("Segoe UI", 10),
        )
        style.configure(
            "Treeview.Heading",
            background="#DBEAFE",
            foreground="#1E3A8A",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
        )
        style.map(
            "Treeview",
            background=[("selected", "#2563EB")],
            foreground=[("selected", "#FFFFFF")],
        )
        style.configure(
            "TCombobox",
            fieldbackground="#FFFFFF",
            background="#EFF6FF",
            foreground="#1E293B",
            font=("Segoe UI", 10),
        )

    def build_ui(self) -> None:
        """Build the header, dashboard, left student panel, and right attendance panel."""
        # 1. Top Header Banner
        header = tk.Frame(self.root, bg="#1D4ED8", height=68)
        header.pack(fill="x", side="top")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="Smart Attendance Tracker",
            font=("Segoe UI", 20, "bold"),
            bg="#1D4ED8",
            fg="#FFFFFF",
        ).pack(side="left", padx=24, pady=14)

        tk.Label(
            header,
            text=f"Today: {self.today_str}",
            font=("Segoe UI", 11, "bold"),
            bg="#1E40AF",
            fg="#E0F2FE",
            padx=12,
            pady=6,
        ).pack(side="right", padx=24, pady=16)

        # 2. Dashboard Section
        dashboard_wrapper = tk.Frame(self.root, bg="#F0F6FF")
        dashboard_wrapper.pack(fill="x", padx=20, pady=(14, 8))

        dashboard_top = tk.Frame(dashboard_wrapper, bg="#F0F6FF")
        dashboard_top.pack(fill="x", pady=(0, 6))

        tk.Label(
            dashboard_top,
            text="Dashboard",
            font=("Segoe UI", 13, "bold"),
            bg="#F0F6FF",
            fg="#1E3A8A",
        ).pack(side="left")

        self.dashboard_subtitle_var = tk.StringVar(value=f"Summary for {self.today_str}")
        tk.Label(
            dashboard_top,
            textvariable=self.dashboard_subtitle_var,
            font=("Segoe UI", 10),
            bg="#F0F6FF",
            fg="#475569",
        ).pack(side="right")

        cards_frame = tk.Frame(dashboard_wrapper, bg="#F0F6FF")
        cards_frame.pack(fill="x")
        for col in range(4):
            cards_frame.columnconfigure(col, weight=1, uniform="card")

        self.total_students_var = tk.StringVar(value="0")
        self.present_students_var = tk.StringVar(value="0")
        self.absent_students_var = tk.StringVar(value="0")
        self.attendance_pct_var = tk.StringVar(value="0.0%")

        self._create_dashboard_card(
            cards_frame, 0, "Total Students", self.total_students_var, "#2563EB", "#EFF6FF"
        )
        self._create_dashboard_card(
            cards_frame, 1, "Present Students", self.present_students_var, "#16A34A", "#F0FDF4"
        )
        self._create_dashboard_card(
            cards_frame, 2, "Absent Students", self.absent_students_var, "#DC2626", "#FEF2F2"
        )
        self._create_dashboard_card(
            cards_frame, 3, "Attendance Percentage", self.attendance_pct_var, "#0284C7", "#F0F9FF"
        )

        # 3. Main Content Area (Left: Students & Marking, Right: Attendance Records)
        main_frame = tk.Frame(self.root, bg="#F0F6FF")
        main_frame.pack(fill="both", expand=True, padx=20, pady=(4, 10))
        main_frame.columnconfigure(0, weight=5)
        main_frame.columnconfigure(1, weight=7)
        main_frame.rowconfigure(0, weight=1)

        self._build_left_panel(main_frame)
        self._build_right_panel(main_frame)

        # 4. Bottom Status Bar
        self.status_var = tk.StringVar(
            value="Ready. Add students or select a student from the list to mark attendance."
        )
        status_bar = tk.Label(
            self.root,
            textvariable=self.status_var,
            anchor="w",
            font=("Segoe UI", 9),
            bg="#DBEAFE",
            fg="#1E3A8A",
            padx=16,
            pady=6,
        )
        status_bar.pack(fill="x", side="bottom")

    def _create_dashboard_card(
        self,
        parent: tk.Frame,
        column: int,
        title: str,
        value_var: tk.StringVar,
        accent_color: str,
        bg_color: str,
    ) -> None:
        """Create a single metric card in the dashboard row."""
        pad_left = 0 if column == 0 else 8
        pad_right = 0 if column == 3 else 8

        card = tk.Frame(
            parent,
            bg="#FFFFFF",
            highlightbackground="#BFDBFE",
            highlightthickness=1,
        )
        card.grid(row=0, column=column, sticky="ew", padx=(pad_left, pad_right))

        # Colored left accent stripe
        stripe = tk.Frame(card, bg=accent_color, width=6)
        stripe.pack(side="left", fill="y")

        body = tk.Frame(card, bg=bg_color, padx=14, pady=10)
        body.pack(side="left", fill="both", expand=True)

        tk.Label(
            body,
            text=title,
            font=("Segoe UI", 10, "bold"),
            bg=bg_color,
            fg="#475569",
            anchor="w",
        ).pack(fill="x")

        tk.Label(
            body,
            textvariable=value_var,
            font=("Segoe UI", 20, "bold"),
            bg=bg_color,
            fg=accent_color,
            anchor="w",
        ).pack(fill="x", pady=(2, 0))

    def _build_left_panel(self, parent: tk.Frame) -> None:
        """Build the Add Student form, Student List, and Mark Attendance controls."""
        left_card = tk.Frame(
            parent,
            bg="#FFFFFF",
            highlightbackground="#BFDBFE",
            highlightthickness=1,
            padx=16,
            pady=14,
        )
        left_card.grid(row=0, column=0, sticky="nsew", padx=(0, 10))

        # --- Add Student Section ---
        tk.Label(
            left_card,
            text="Add Student",
            font=("Segoe UI", 12, "bold"),
            bg="#FFFFFF",
            fg="#1E3A8A",
        ).pack(anchor="w", pady=(0, 8))

        form_frame = tk.Frame(left_card, bg="#FFFFFF")
        form_frame.pack(fill="x", pady=(0, 10))
        form_frame.columnconfigure(1, weight=1)

        tk.Label(
            form_frame,
            text="Student Name:",
            font=("Segoe UI", 10),
            bg="#FFFFFF",
            fg="#334155",
        ).grid(row=0, column=0, sticky="w", pady=4, padx=(0, 8))

        self.name_entry = tk.Entry(
            form_frame,
            font=("Segoe UI", 10),
            bg="#F8FAFC",
            fg="#0F172A",
            relief="solid",
            bd=1,
        )
        self.name_entry.grid(row=0, column=1, sticky="ew", pady=4, ipady=4)

        tk.Label(
            form_frame,
            text="Roll Number:",
            font=("Segoe UI", 10),
            bg="#FFFFFF",
            fg="#334155",
        ).grid(row=1, column=0, sticky="w", pady=4, padx=(0, 8))

        self.roll_entry = tk.Entry(
            form_frame,
            font=("Segoe UI", 10),
            bg="#F8FAFC",
            fg="#0F172A",
            relief="solid",
            bd=1,
        )
        self.roll_entry.grid(row=1, column=1, sticky="ew", pady=4, ipady=4)
        self.roll_entry.bind("<Return>", lambda _event: self.add_student())

        self.add_student_btn = tk.Button(
            left_card,
            text="Add Student",
            command=self.add_student,
            font=("Segoe UI", 10, "bold"),
            bg="#2563EB",
            fg="#FFFFFF",
            activebackground="#1D4ED8",
            activeforeground="#FFFFFF",
            relief="flat",
            cursor="hand2",
            pady=7,
        )
        self.add_student_btn.pack(fill="x", pady=(0, 14))

        # --- Student List Section ---
        tk.Label(
            left_card,
            text="Student List (Select a student to mark attendance)",
            font=("Segoe UI", 11, "bold"),
            bg="#FFFFFF",
            fg="#1E3A8A",
        ).pack(anchor="w", pady=(0, 6))

        list_frame = tk.Frame(left_card, bg="#FFFFFF")
        list_frame.pack(fill="both", expand=True)

        student_scroll = ttk.Scrollbar(list_frame, orient="vertical")
        self.student_tree = ttk.Treeview(
            list_frame,
            columns=("roll", "name"),
            show="headings",
            selectmode="browse",
            yscrollcommand=student_scroll.set,
        )
        student_scroll.config(command=self.student_tree.yview)

        self.student_tree.heading("roll", text="Roll Number")
        self.student_tree.heading("name", text="Student Name")
        self.student_tree.column("roll", width=110, anchor="center")
        self.student_tree.column("name", width=220, anchor="w")

        self.student_tree.pack(side="left", fill="both", expand=True)
        student_scroll.pack(side="right", fill="y")
        self.student_tree.bind("<<TreeviewSelect>>", self.on_student_select)

        # --- Mark Attendance Section ---
        mark_box = tk.Frame(
            left_card,
            bg="#EFF6FF",
            highlightbackground="#BFDBFE",
            highlightthickness=1,
            padx=12,
            pady=10,
        )
        mark_box.pack(fill="x", pady=(12, 0))

        self.selected_student_var = tk.StringVar(value="Selected Student: None")
        tk.Label(
            mark_box,
            textvariable=self.selected_student_var,
            font=("Segoe UI", 10, "bold"),
            bg="#EFF6FF",
            fg="#1E3A8A",
            anchor="w",
        ).pack(fill="x", pady=(0, 8))

        btn_row = tk.Frame(mark_box, bg="#EFF6FF")
        btn_row.pack(fill="x")
        btn_row.columnconfigure(0, weight=1)
        btn_row.columnconfigure(1, weight=1)

        self.present_btn = tk.Button(
            btn_row,
            text="Present",
            command=lambda: self.mark_attendance("Present"),
            font=("Segoe UI", 10, "bold"),
            bg="#16A34A",
            fg="#FFFFFF",
            activebackground="#15803D",
            activeforeground="#FFFFFF",
            relief="flat",
            cursor="hand2",
            pady=8,
        )
        self.present_btn.grid(row=0, column=0, sticky="ew", padx=(0, 6))

        self.absent_btn = tk.Button(
            btn_row,
            text="Absent",
            command=lambda: self.mark_attendance("Absent"),
            font=("Segoe UI", 10, "bold"),
            bg="#DC2626",
            fg="#FFFFFF",
            activebackground="#B91C1C",
            activeforeground="#FFFFFF",
            relief="flat",
            cursor="hand2",
            pady=8,
        )
        self.absent_btn.grid(row=0, column=1, sticky="ew", padx=(6, 0))

    def _build_right_panel(self, parent: tk.Frame) -> None:
        """Build the View Attendance table, Date Filter, and Export button."""
        right_card = tk.Frame(
            parent,
            bg="#FFFFFF",
            highlightbackground="#BFDBFE",
            highlightthickness=1,
            padx=16,
            pady=14,
        )
        right_card.grid(row=0, column=1, sticky="nsew", padx=(10, 0))

        # Top header + filter controls
        top_row = tk.Frame(right_card, bg="#FFFFFF")
        top_row.pack(fill="x", pady=(0, 10))

        tk.Label(
            top_row,
            text="View Attendance",
            font=("Segoe UI", 12, "bold"),
            bg="#FFFFFF",
            fg="#1E3A8A",
        ).pack(side="left")

        filter_frame = tk.Frame(top_row, bg="#FFFFFF")
        filter_frame.pack(side="right")

        tk.Label(
            filter_frame,
            text="Select Date:",
            font=("Segoe UI", 10),
            bg="#FFFFFF",
            fg="#334155",
        ).pack(side="left", padx=(0, 6))

        self.date_var = tk.StringVar(value=self.today_str)
        self.date_combo = ttk.Combobox(
            filter_frame,
            textvariable=self.date_var,
            width=14,
            font=("Segoe UI", 10),
        )
        self.date_combo.pack(side="left", padx=(0, 6))
        self.date_combo.bind("<<ComboboxSelected>>", lambda _e: self.refresh_attendance_view())
        self.date_combo.bind("<Return>", lambda _e: self.refresh_attendance_view())

        self.view_btn = tk.Button(
            filter_frame,
            text="View",
            command=self.refresh_attendance_view,
            font=("Segoe UI", 9, "bold"),
            bg="#2563EB",
            fg="#FFFFFF",
            activebackground="#1D4ED8",
            activeforeground="#FFFFFF",
            relief="flat",
            cursor="hand2",
            padx=12,
            pady=4,
        )
        self.view_btn.pack(side="left", padx=(0, 6))

        self.today_btn = tk.Button(
            filter_frame,
            text="Today",
            command=self.show_today_attendance,
            font=("Segoe UI", 9, "bold"),
            bg="#DBEAFE",
            fg="#1E3A8A",
            activebackground="#BFDBFE",
            activeforeground="#1E3A8A",
            relief="flat",
            cursor="hand2",
            padx=10,
            pady=4,
        )
        self.today_btn.pack(side="left")

        # Attendance Records Table
        table_frame = tk.Frame(right_card, bg="#FFFFFF")
        table_frame.pack(fill="both", expand=True)

        att_scroll = ttk.Scrollbar(table_frame, orient="vertical")
        self.attendance_tree = ttk.Treeview(
            table_frame,
            columns=("name", "roll", "date", "status"),
            show="headings",
            yscrollcommand=att_scroll.set,
        )
        att_scroll.config(command=self.attendance_tree.yview)

        self.attendance_tree.heading("name", text="Student Name")
        self.attendance_tree.heading("roll", text="Roll Number")
        self.attendance_tree.heading("date", text="Date")
        self.attendance_tree.heading("status", text="Status")

        self.attendance_tree.column("name", width=180, anchor="w")
        self.attendance_tree.column("roll", width=110, anchor="center")
        self.attendance_tree.column("date", width=110, anchor="center")
        self.attendance_tree.column("status", width=100, anchor="center")

        # Color tags for Present and Absent rows
        self.attendance_tree.tag_configure("Present", foreground="#15803D")
        self.attendance_tree.tag_configure("Absent", foreground="#B91C1C")

        self.attendance_tree.pack(side="left", fill="both", expand=True)
        att_scroll.pack(side="right", fill="y")

        # Export Button Footer
        export_row = tk.Frame(right_card, bg="#FFFFFF")
        export_row.pack(fill="x", pady=(12, 0))

        self.export_btn = tk.Button(
            export_row,
            text="Export Attendance",
            command=self.export_attendance,
            font=("Segoe UI", 10, "bold"),
            bg="#0284C7",
            fg="#FFFFFF",
            activebackground="#0369A1",
            activeforeground="#FFFFFF",
            relief="flat",
            cursor="hand2",
            padx=18,
            pady=8,
        )
        self.export_btn.pack(side="right")

    # ------------------------------------------------------------------
    # Core Features
    # ------------------------------------------------------------------
    def add_student(self) -> None:
        """Validate inputs, prevent duplicate roll numbers, and save a new student."""
        name = self.name_entry.get().strip()
        roll_number = self.roll_entry.get().strip()

        if not name:
            messagebox.showwarning("Input Error", "Please enter the student's name.")
            self.name_entry.focus_set()
            return

        if not roll_number:
            messagebox.showwarning("Input Error", "Please enter the student's roll number.")
            self.roll_entry.focus_set()
            return

        # Prevent duplicate roll numbers (case-insensitive check)
        for student in self.students:
            if student["roll_number"].lower() == roll_number.lower():
                messagebox.showerror(
                    "Duplicate Roll Number",
                    f"Roll number '{roll_number}' already exists for {student['name']}.",
                )
                self.roll_entry.focus_set()
                return

        self.students.append({"roll_number": roll_number, "name": name})
        self.save_students()

        self.name_entry.delete(0, tk.END)
        self.roll_entry.delete(0, tk.END)
        self.name_entry.focus_set()

        self.refresh_student_list()
        self.update_dashboard()

        self.status_var.set(f"Added student: {name} (Roll No: {roll_number}).")
        messagebox.showinfo("Student Added", f"Student '{name}' (Roll No: {roll_number}) added.")

    def on_student_select(self, _event=None) -> None:
        """Update the selected student label when a row is clicked in the student list."""
        selected = self.get_selected_student()
        if selected:
            self.selected_student_var.set(
                f"Selected Student: {selected['name']} (Roll No: {selected['roll_number']})"
            )
        else:
            self.selected_student_var.set("Selected Student: None")

    def get_selected_student(self):
        """Return the currently selected student dictionary, or None."""
        selection = self.student_tree.selection()
        if not selection:
            return None
        values = self.student_tree.item(selection[0], "values")
        if not values:
            return None
        return {"roll_number": str(values[0]), "name": str(values[1])}

    def mark_attendance(self, status: str) -> None:
        """Mark or update attendance for the selected student on today's date."""
        selected = self.get_selected_student()
        if not selected:
            messagebox.showwarning(
                "No Student Selected",
                "Please select a student from the Student List first.",
            )
            return

        roll_number = selected["roll_number"]
        name = selected["name"]
        today = self.today_str

        # Check if an attendance record already exists for this student on today's date
        updated = False
        for record in self.attendance_records:
            if (
                record["roll_number"].lower() == roll_number.lower()
                and record["date"] == today
            ):
                record["status"] = status
                record["name"] = name
                updated = True
                break

        if not updated:
            self.attendance_records.append(
                {
                    "name": name,
                    "roll_number": roll_number,
                    "date": today,
                    "status": status,
                }
            )

        self.save_attendance()

        # Switch view to today's date so the user immediately sees the saved record
        self.date_var.set(today)
        self.refresh_date_options()
        self.refresh_attendance_view()

        action_word = "updated to" if updated else "marked as"
        msg = f"Attendance for {name} (Roll No: {roll_number}) {action_word} {status} on {today}."
        self.status_var.set(msg)
        messagebox.showinfo("Attendance Saved", msg)

    def show_today_attendance(self) -> None:
        """Reset the date filter to today's date and refresh the view."""
        self.date_var.set(self.today_str)
        self.refresh_attendance_view()

    def get_filtered_records(self):
        """Validate the selected date filter and return matching attendance records."""
        selected_date = self.date_var.get().strip()

        if not selected_date or selected_date == "All Dates":
            return "All Dates", list(self.attendance_records)

        # Validate YYYY-MM-DD date format
        try:
            datetime.strptime(selected_date, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror(
                "Invalid Date",
                "Please enter a valid date in YYYY-MM-DD format, or choose 'All Dates'.",
            )
            return None, []

        filtered = [r for r in self.attendance_records if r["date"] == selected_date]
        return selected_date, filtered

    def refresh_student_list(self) -> None:
        """Reload the student list Treeview."""
        for item in self.student_tree.get_children():
            self.student_tree.delete(item)

        for student in self.students:
            self.student_tree.insert(
                "", tk.END, values=(student["roll_number"], student["name"])
            )

        self.on_student_select()

    def refresh_date_options(self) -> None:
        """Populate the date dropdown with 'All Dates', today, and recorded dates."""
        dates = {record["date"] for record in self.attendance_records}
        dates.add(self.today_str)
        sorted_dates = sorted(dates, reverse=True)
        self.date_combo["values"] = ["All Dates"] + sorted_dates

    def refresh_attendance_view(self) -> None:
        """Update the attendance table and dashboard based on the selected date."""
        selected_date, records = self.get_filtered_records()
        if selected_date is None:
            return

        for item in self.attendance_tree.get_children():
            self.attendance_tree.delete(item)

        for record in records:
            self.attendance_tree.insert(
                "",
                tk.END,
                values=(
                    record["name"],
                    record["roll_number"],
                    record["date"],
                    record["status"],
                ),
                tags=(record["status"],),
            )

        self.update_dashboard(selected_date, records)

    def update_dashboard(self, selected_date: str = None, filtered_records=None) -> None:
        """Recalculate and display dashboard metrics."""
        if selected_date is None or filtered_records is None:
            selected_date, filtered_records = self.get_filtered_records()
            if selected_date is None:
                return

        total_students = len(self.students)
        present_count = sum(1 for r in filtered_records if r["status"] == "Present")
        absent_count = sum(1 for r in filtered_records if r["status"] == "Absent")

        if selected_date == "All Dates":
            total_marked = present_count + absent_count
            percentage = (present_count / total_marked * 100) if total_marked > 0 else 0.0
            self.dashboard_subtitle_var.set("Summary for All Dates")
        else:
            percentage = (present_count / total_students * 100) if total_students > 0 else 0.0
            self.dashboard_subtitle_var.set(f"Summary for {selected_date}")

        self.total_students_var.set(str(total_students))
        self.present_students_var.set(str(present_count))
        self.absent_students_var.set(str(absent_count))
        self.attendance_pct_var.set(f"{percentage:.1f}%")

    def export_attendance(self) -> None:
        """Export the currently viewed attendance records to a user-chosen CSV file."""
        selected_date, records = self.get_filtered_records()
        if selected_date is None:
            return

        if not records:
            messagebox.showwarning(
                "No Records",
                "There are no attendance records to export for the selected date.",
            )
            return

        default_name = (
            "attendance_report_all.csv"
            if selected_date == "All Dates"
            else f"attendance_report_{selected_date}.csv"
        )

        file_path = filedialog.asksaveasfilename(
            title="Export Attendance Report",
            initialfile=default_name,
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
        )
        if not file_path:
            return

        try:
            with open(file_path, mode="w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(ATTENDANCE_HEADERS)
                for record in records:
                    writer.writerow(
                        [
                            record["name"],
                            record["roll_number"],
                            record["date"],
                            record["status"],
                        ]
                    )
        except OSError as exc:
            messagebox.showerror("Export Failed", f"Could not save file:\n{exc}")
            return

        self.status_var.set(f"Exported {len(records)} record(s) to {file_path}.")
        messagebox.showinfo(
            "Export Successful",
            f"Exported {len(records)} attendance record(s) to:\n{file_path}",
        )


def main() -> None:
    """Start the Smart Attendance Tracker application."""
    root = tk.Tk()
    SmartAttendanceApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
