# TO-DO LIST APPLICATION

## Project Overview

The To-Do List Application is a Python-based desktop application developed using the Tkinter library. It is designed to help users manage their daily tasks in an organized and efficient way. The application provides a graphical user interface where users can add new tasks, edit existing tasks, mark tasks as completed, delete tasks, and search through their task list.

This project is useful for students, professionals, and general users who want a simple digital tool to track their daily work. It supports task priority levels and optional notes so that tasks can be categorized and managed more effectively. The application also uses a local JSON file to store task data permanently, which means the tasks remain available even after the program is closed and reopened.

The interface is designed to be clean, modern, and easy to use. The screen is divided into a task input section, a task display section, and a status bar. This makes the application user-friendly and suitable for beginners learning Python GUI programming.

---

## Objectives

* To develop a simple and functional task management application using Python.
* To allow users to add, edit, complete, and delete tasks easily.
* To provide a search feature for quickly finding tasks.
* To support task priority levels for better organization.
* To store task data locally using a JSON file.
* To create a visually attractive and user-friendly interface.
* To improve productivity by helping users track daily responsibilities.
* To demonstrate practical use of Tkinter, file handling, and object-oriented programming.

---

## Technologies Used

| Technology | Purpose                          |
| ---------- | -------------------------------- |
| Python     | Main programming language        |
| Tkinter    | GUI development                  |
| JSON       | Storing task data locally        |
| OS module  | Checking and loading saved files |

---

## Features of the Application

### 1. Add Task

Users can enter a task title, an optional note, and a priority level. After clicking the add button, the task is saved and displayed in the task list.

### 2. Edit Task

Users can select any existing task and update:

* task title
* note
* priority level

This allows flexible task management when task details change.

### 3. Mark Completed

Users can select a task and mark it as completed. Completed tasks are clearly shown in the task list with a status label.

### 4. Delete Task

Users can remove any unwanted task from the list. A confirmation dialog appears before deletion to avoid accidental removal.

### 5. Search Functionality

The search box helps users filter tasks quickly based on:

* task title
* note
* priority

This is useful when there are many tasks in the list.

### 6. Priority Management

Each task can be assigned one of the following priority levels:

* Low
* Medium
* High

This helps users focus on important tasks first.

### 7. Data Persistence

All tasks are saved in a local JSON file named `todo_data.json`. Even after closing the app, the task list remains available when the app is opened again.

### 8. User-Friendly Interface

The application uses:

* a header section
* a left-side task input panel
* a right-side task list panel
* a bottom status bar

This layout makes the app neat, readable, and easy to navigate.

---

## System Workflow

1. The user opens the application.
2. Previously saved tasks are loaded automatically from the JSON file.
3. The user enters a task title, note, and priority.
4. The task is added to the list.
5. The user can edit, complete, delete, or search tasks.
6. Every change is saved automatically.
7. When the app is reopened, the saved task data is loaded again.

---

## User Interface Description

The application interface is divided into three main parts:

### Left Panel

This panel is used for task creation and task actions. It contains:

* Task title entry box
* Optional note entry box
* Priority dropdown
* Add Task button
* Edit Task button
* Mark Completed button
* Delete Task button

### Right Panel

This panel displays the task list. It contains:

* Search box
* Task count display
* Scrollable task list

### Bottom Bar

This bar shows:

* Save Tasks button
* Refresh button
* Current status message
* Pending and completed task counts

The interface uses bright buttons, clean spacing, and a simple color theme to improve readability and usability.

---

## Advantages of the Project

* Simple and easy to use
* Helps organize daily tasks
* Supports task priority and notes
* Includes search functionality
* Saves data permanently in a file
* Useful for beginners learning Python GUI programming
* Clean and modern interface
* Lightweight and fast desktop application

---

## Enhancements

The following features can be added in future versions:

### 1. Due Date Support

Each task can include a deadline or due date.

### 2. Reminder Notifications

The app can send alerts or popup reminders for important tasks.

### 3. Dark Mode

A dark theme can be added for better night-time usability.

### 4. Task Categories

Tasks can be grouped into categories such as:

* Work
* Study
* Personal
* Shopping

### 5. Drag and Drop Sorting

Users can rearrange tasks based on priority or preference.

### 6. Cloud Storage

Tasks can be stored online using Firebase or another database system.

### 7. Multi-User Support

Different users can maintain separate task lists.

### 8. Mobile App Version

The same project can later be converted into an Android or iOS app.

---

## Limitations

### 1. Local Storage Only

The current version stores data only on the device in a JSON file.

### 2. No Reminder System

The application does not currently provide notifications or alarms.

### 3. Single User Use

The app does not support multiple user accounts.

### 4. No Advanced Filters

Filtering is limited to a simple search based on task text, note, and priority.

### 5. No Cloud Backup

If the JSON file is deleted manually, the data will be lost.

---

## Testing

The application was tested for the following functions:

* adding tasks
* editing tasks
* marking tasks as completed
* deleting tasks
* searching tasks
* loading saved data
* saving updated task data
* handling empty input fields

All major features worked successfully without errors.

---

## Sample Output Screenshots

### Screenshot 1 – Home Screen

Attach a screenshot showing the full application window with the task input panel and task list panel.

<img width="1027" height="851" alt="image" src="https://github.com/user-attachments/assets/ea81f706-e270-4831-8347-e3b98bee403e" />

### Screenshot 2 – Add Task Section

Attach a screenshot showing the task title, note, and priority fields.

<img width="1027" height="858" alt="image" src="https://github.com/user-attachments/assets/c8eba7f3-9a34-4efc-9af4-b2b9bc5736e7" />

### Screenshot 3 – Task Added Successfully

Attach a screenshot showing a newly added task in the task list.

<img width="1031" height="851" alt="image" src="https://github.com/user-attachments/assets/54d65858-d17e-4c68-8681-d99a0119f9b0" />

### Screenshot 4 – Edit Task Feature

Attach a screenshot showing the task update process or the edited task result.

<img width="1026" height="857" alt="image" src="https://github.com/user-attachments/assets/f5de7717-6186-4f0b-a342-f8a3dd6e3f74" />

### Screenshot 5 – Completed Task View

Attach a screenshot showing a task marked as completed.

<img width="1030" height="849" alt="image" src="https://github.com/user-attachments/assets/26dfed06-0a88-420d-a4cd-ab327beb7562" />


### Screenshot 6 – Delete Task Feature

Attach a screenshot showing task deletion from the list.

<img width="1030" height="855" alt="image" src="https://github.com/user-attachments/assets/b2d09bfc-7642-49f2-b00f-1528bee2c2ff" />

<img width="1029" height="853" alt="image" src="https://github.com/user-attachments/assets/7f1dabeb-dca2-4d97-a500-6fb8800ecedc" />

### Screenshot 7 – Search Functionality

Attach a screenshot showing filtered search results.

<img width="1032" height="855" alt="image" src="https://github.com/user-attachments/assets/cfcd1dfa-7d23-421b-88b3-98edc7f6e7cf" />

### Screenshot 8 – Saved Data Reloaded

Attach a screenshot showing the task list after reopening the application.

<img width="1032" height="852" alt="image" src="https://github.com/user-attachments/assets/78289ebc-023e-4af1-98df-8514505910af" />

---

## Conclusion

The To-Do List Application is a useful and practical Python desktop project that demonstrates the core concepts of GUI programming, file handling, and task management. It helps users maintain and organize their tasks efficiently through a simple and attractive interface.

The project is ideal for beginners because it introduces real-world application development using Python and Tkinter. It can also be enhanced in the future with advanced features such as reminders, due dates, cloud storage, and multi-user support.
