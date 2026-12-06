# Smart Attendance Tracker

A simple, beginner-friendly desktop GUI application built with **Python** and **Tkinter** to manage students, mark daily attendance, view records by date, and export CSV reports. It uses only Python's built-in libraries and stores all data locally in CSV files.

## Features

- **Add Students**: Add a student's name and roll number. Duplicate roll numbers and empty fields are prevented automatically.
- **Mark Attendance**: Select a student from the list and click **Present** or **Absent** for today's date. Marking the same student again on the same date updates their existing record instead of creating a duplicate.
- **View Attendance**: Filter attendance records by any date (`YYYY-MM-DD`) or choose **All Dates**, with quick access to **Today**.
- **Live Dashboard**: Displays **Total Students**, **Present Students**, **Absent Students**, and **Attendance Percentage**.
- **Automatic CSV Storage**: Saves student data to `students.csv` and attendance logs to `attendance.csv` so records persist across restarts.
- **Export Report**: Export the displayed attendance records to a CSV file anywhere on your computer.

## Project Structure

```text
Smart-Attendance-Tracker/
├── main.py           # Complete Tkinter GUI and application logic
├── students.csv      # Saved student roster (Roll Number, Student Name)
├── attendance.csv    # Saved attendance records (Student Name, Roll Number, Date, Status)
└── README.md         # Project guide and instructions
```

## Requirements

- **Python 3.x** (uses only built-in libraries: `tkinter`, `csv`, `os`, `datetime`)
- No extra `pip install` packages required.

## How to Run in VS Code on Windows

1. Open **Visual Studio Code**.
2. Click **File > Open Folder...** and select the `Smart-Attendance-Tracker` folder.
3. Open `main.py` in the editor.
4. Click the **Run Python File** (▶) button in the top-right corner, **or** open the VS Code terminal (`Ctrl + ~`) and run:
   ```powershell
   python main.py
   ```
5. The **Smart Attendance Tracker** window will open.

## How the Code Works (Beginner Guide)

- `ensure_csv_files()`, `load_students()`, `save_students()`, `load_attendance()`, `save_attendance()`: Read and write student and attendance records in `students.csv` and `attendance.csv`.
- `build_ui()`: Creates the header, four dashboard cards, the left panel (Add Student + Student List + Present/Absent buttons), and the right panel (Date Filter + Attendance Table + Export button).
- `add_student()`: Checks for empty inputs and duplicate roll numbers, then saves the new student.
- `mark_attendance(status)`: Records or updates today's attendance (`Present` or `Absent`) for the selected student and refreshes the dashboard and table.
- `refresh_attendance_view()` & `update_dashboard()`: Filters records by the selected date and calculates the dashboard statistics.
- `export_attendance()`: Prompts for a file location and writes the currently filtered attendance records to a `.csv` file.
