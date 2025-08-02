# ✅ CLI Task Tracker — Python Project

This is a command-line based **Task Tracker App** built using Python. It allows users to **add, view, remove**, and optionally **clear all tasks** from a JSON-based task log. Each task is automatically recorded with the date it was added.

---

## 📂 Project Structure
project-folder/
│
├── main.py # Main menu and app controller
├── add_tasks.py # Adds tasks with current date
├── view_tasks.py # Displays tasks with formatted date
├── remove_tasks.py # Deletes task by index
├── clear_tasks.py # Clears all tasks (optional)
├── data.json # Stores user data and tasks
└── README.md # Project overview (you’re here!)

yaml
Copy
Edit

---

## 📦 Features

- Add a task with automatic date tracking 🗓️
- View all completed tasks in a readable format
- Remove any task by number
- Clear all tasks (with confirmation)
- Uses `data.json` to store persistent data
- Simple, modular code with user-friendly CLI

---

## 🧠 Skills Demonstrated

- Python (files, loops, lists, dicts)
- JSON file handling
- Modular programming
- CLI user interaction
- Error handling and validations
- Optional: datetime formatting and progress planning

---

## 📁 Sample `data.json` Format

```json
{
  "user": "Aynee Khan",
  "goals": [
    "Finish Python CLI",
    "Do IELTS Listening Practice",
    "Read 20 mins"
  ],
  "completed_tasks": [
    {"task": "Read 20 mins", "date": "2025-07-28"}
  ],
  "status": "focused"
}
💬 How to Use
Run main.py

Select an option:

Add task ✅

View task 👀

Remove task ❌

Clear all tasks 🔄

Exit 🚪

Your data will be saved in data.json

📝 Honesty Note
This project is fully created by Qurat Ul Ain as part of her study and skill-building journey.
The structure and code are her own, and this README is only polished using AI to improve presentation — no code has been auto-generated or copied from external sources.

🚀 Future Possibilities
Add task filtering (by date or keyword)

Goal completion tracker based on matches

Turn it into a Web App (Flask or Django)

Add login system and password protection

🎓 Why This Project?
Aynee is preparing for IELTS, study abroad, and scholarship applications, and this project helps her:

Track real tasks daily

Build a public portfolio on GitHub

Practice modular Python

Add value to her CV and Final Year Project preparation

💡 This is one of the starter projects on the journey to build DeepFocus+, a smart productivity planner for study and focus.

