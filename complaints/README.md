# Smart City Complaint Management System

## Project Overview

The **Smart City Complaint Management System** is a web-based application for citizens to report city-related issues such as broken streetlights, water supply problems, and garbage collection delays. It uses machine learning to prioritize complaints and routes them to the correct municipal department.

This project improves communication between citizens and government authorities, promoting faster issue resolution and better city management.

---

## Features

- **User Complaint Registration**: Submit complaints with location, photo, and description.
- **ML-Based Urgency Detection**: Predicts complaint urgency automatically.
- **Admin Dashboard**: View all complaints, filter by status, mark them as “Done”.
- **Map Integration**: Visualize complaint locations using Leaflet / Google Maps.
- **Email Notifications**: Optional status notifications to users.

---

## Technology Stack

| Component         | Technology / Library                | Purpose                                          |
| ----------------- | ----------------------------------- | ------------------------------------------------ |
| Programming       | Python                              | Backend logic and ML integration                 |
| Backend Framework | Django                              | Web framework for handling requests and database |
| Frontend          | HTML, CSS, JavaScript               | User interface and dashboard                     |
| Database          | SQLite / MySQL                      | Stores complaint data and user info              |
| Machine Learning  | Scikit-learn, Pandas, NumPy, Joblib | Predict complaint urgency                        |
| Maps Integration  | Leaflet / Google Maps API           | Visualize complaint locations                    |
| Version Control   | Optional (manual copy)              | Manage project files                             |

---

## Installation (Windows)

1. **Install Python 3.13+**  
   Download from [Python Official Website](https://www.python.org/downloads/) and add to PATH.

2. **Download / Copy Project Files**  
   Place the project folder anywhere on your system, e.g., `C:\citycomplaint`.

3. **Open Command Prompt** and navigate to the project folder:
   ```bash
   cd C:\citycomplaint
   ```
