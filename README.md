# Smart Project Management Assistant

## Description

Smart Project Management Assistant is an AI-enabled project management system built using FastAPI and MySQL. The system helps organizations manage projects, tasks, users, and sprints efficiently. It also provides AI-powered features such as task estimation, risk analysis, workload distribution, and project tracking.

## Features

### Core Features

* User Authentication using JWT
* Dashboard Analytics
* Project Management
* Task Management
* User Management
* Sprint Management

### AI-Powered Features

* Task Estimation
* Risk Analysis
* Workload Distribution
* Project Progress Tracking

## Technologies Used

### Backend

* FastAPI
* Python
* Pydantic
* JWT Authentication

### Database

* MySQL

### Tools

* Postman (API Testing)
* Uvicorn (Application Server)

## Project Modules

### Authentication

* Login API
* JWT Token Generation
* Protected Dashboard Access

### Dashboard

* Total Projects Count
* Total Tasks Count
* Total Users Count
* Total Sprints Count

### Project Management

* Create Project
* View Projects
* Get Project by ID

### Task Management

* Create Task
* View Tasks
* Get Task by ID

### User Management

* Create User
* View Users
* Get User by ID

### Sprint Management

* Create Sprint
* View Sprints
* Get Sprint by ID

### AI Features

#### Task Estimation

Estimates development effort based on task complexity.

#### Risk Analysis

Analyzes project risk using:

* Budget
* Team Size
* Deadline

#### Workload Distribution

Calculates workload distribution among team members.

#### Project Tracking

Tracks project progress based on completed tasks.

## API Endpoints

### Authentication

* POST /login

### Dashboard

* GET /dashboard

### Projects

* POST /projects
* GET /projects
* GET /projects/{project_id}

### Tasks

* POST /tasks
* GET /tasks
* GET /tasks/{task_id}

### Users

* POST /users
* GET /users
* GET /users/{user_id}

### Sprints

* POST /sprints
* GET /sprints
* GET /sprints/{sprint_id}

### AI APIs

* POST /estimate-task
* POST /risk-analysis
* POST /workload-distribution
* POST /project-tracking

## Project Structure

SmartPMAssistant/

├── main.py

├── database.py

├── schemas.py

├── authentication.py

├── requirements.txt

├── README.md

├── main_backup.py

└── Screenshots/

```
├── 01_Home_API.png

├── 02_Login_API.png

├── 03_Dashboard_API.png

├── 04_Create_Project_API.png

├── 05_Create_Task_API.png

├── 06_Create_User_API.png

├── 07_Create_Sprint_API.png

├── 08_Task_Estimation_API.png

├── 09_Risk_Analysis_API.png

├── 10_Workload_Distribution_API.png

└── 11_Project_Tracking_API.png
```

## Installation

1. Clone the repository
2. Install dependencies

pip install -r requirements.txt

3. Configure MySQL database
4. Run the application

uvicorn main:app --reload

## API Documentation

Open Swagger UI:

http://127.0.0.1:8000/docs

## Testing

All APIs were tested successfully using Postman and documented with screenshots.

## Future Enhancements

* React Frontend Integration
* AI Model Integration (OpenAI/Gemini)
* Email Notifications
* Project Reports and Analytics
* Cloud Deployment

## Conclusion

The Smart Project Management Assistant successfully provides project planning, task tracking, sprint management, workload analysis, risk identification, and project monitoring using FastAPI and MySQL with JWT-based authentication.
