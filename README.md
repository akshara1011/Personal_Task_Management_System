# Task Manager Web Application (Full Stack)

A **full-stack Task Manager web application** built using **Flask (Python)** for the backend and **HTML, CSS, and JavaScript** for the frontend.  
The application demonstrates **authentication, REST APIs, CRUD operations, session management, and responsive UI design**.

This project was developed as part of my internship application to demonstrate my understanding of **full-stack development fundamentals**.
---
## Key Features

### Authentication & Security
- User registration and login
- Session-based authentication using Flask-Session
- Password hashing using Werkzeug
- Protected routes for authenticated users only

### Task Management (CRUD)
- Create, read, update, and delete tasks
- Tasks are user-specific (data isolation per user)
- Mark tasks as completed
- Completed tasks are automatically moved to a separate section

### Task Organization
- Task categories: Inbox, Work, Personal
- Completed tasks are handled separately
- Clean and structured task filtering logic

### User Profile & Settings
- View logged-in user details
- Change password securely
- Logout functionality
- Persistent dark mode preference

### UI & UX
- Responsive layout
- Animated login and registration pages
- Consistent theme across all pages
- Dark mode support
- Smooth transitions and hover effects
---
## Technology Stack

### Frontend
- HTML5
- CSS3 (animations, transitions, responsive layout)
- JavaScript (Vanilla JS)

### Backend
- Python
- Flask
- Flask-Session
- Flask-CORS
- Werkzeug (password hashing)

### Database
- JSON-based data storage (for simplicity and learning purposes)
---
## Project Structure
PERSONAL_TASK_MANAGER/
│
├── backend/
│   ├── app.py            # Main Flask application
│   ├── auth.py           # Authentication routes
│   ├── tasks.py          # Task CRUD APIs
│   ├── model.py          # Database read/write helpers
│   ├── database.json     # JSON data storage
│   └── requirements.txt
│
├── frontend/
│   ├── css/
│   │   └── style.css     # Global styles and animations
│   ├── js/
│   │   ├── api.js        # Base API configuration
│   │   ├── auth.js       # Authentication logic
│   │   └── tasks.js      # Task handling logic
│   ├── index.html        # Entry point
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   └── profile.html
│
└── README.md
---
## How to Run the Project
### 1. Clone the Repository
```bash
git clone <repository-url>
cd PERSONAL_TASK_MANAGER
2.Create Virtual Environment
python -m venv venv
source venv/bin/activate
3. Install Dependencies
pip install -r backend/requirements.txt
4. Run the Application
cd backend
python app.py
5. Open in Browser
http://127.0.0.1:5000/
⚠️ The frontend is served directly by Flask to ensure session authentication works correctly.

Application Workflow
	1.	User opens the application
	2.	User registers or logs in
	3.	Authenticated users are redirected to the dashboard
	4.	Users can manage tasks (Create, Edit, Complete, Delete)
	5.	Completed tasks are moved to the Completed section
	6.	Users can access profile settings to update password or logout
⸻
Design Decisions
	•	Session-based authentication was chosen for simplicity and security
	•	Flask Blueprints used to maintain modular backend code
	•	Vanilla JavaScript used to demonstrate core DOM and API handling skills
	•	JSON database used for learning and easy inspection of data
⸻
Future Improvements
	•	Replace JSON storage with SQLite/PostgreSQL
	•	Add due dates and calendar view
	•	Implement task search and filters
	•	Add role-based access control
	•	Deploy the application to a cloud platform
⸻
Author

Akshara
B.Tech (CSE – AI & ML)
Aspiring Full Stack Developer
______
Note to Reviewers

This project was built from scratch without using frontend frameworks to demonstrate a strong understanding of core web development concepts, backend logic, and UI design fundamentals.
