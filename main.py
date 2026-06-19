from fastapi import FastAPI


from database import (
    db,
    cursor,
    SECRET_KEY,
    ALGORITHM
)

from schemas import (
    Project,
    Task,
    User,
    Sprint,
    Login,
    TaskEstimate,
    RiskAnalysis,
    WorkloadDistribution,
    ProjectTracking
)

from authentication import (
    create_access_token,
    verify_jwt_token
)

from jose import jwt

app = FastAPI(
    title="Smart Project Management Assistant"
)
# =====================================
# Home API
# =====================================
@app.get("/")
def home():
    return {
        "status": "success",
        "message": "Smart Project Management Assistant Backend Running"
    }


# =====================================
# Project APIs
# =====================================
@app.post("/projects")
def create_project(project: Project):

    query = """
    INSERT INTO projects
    (
        project_id,
        project_name,
        description,
        status,
        priority,
        start_date,
        end_date,
        project_manager,
        team_members,
        budget,
        progress,
        technology_stack,
        client_name,
        created_at
    )
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """

    values = (
        project.project_id,
        project.project_name,
        project.description,
        project.status,
        project.priority,
        project.start_date,
        project.end_date,
        project.project_manager,
        project.team_members,
        project.budget,
        project.progress,
        project.technology_stack,
        project.client_name,
        project.created_at
    )

    cursor.execute(query, values)
    db.commit()

    return {
        "message": "Project Stored In MySQL Successfully"
    }


@app.get("/projects")
def get_projects():

    cursor.execute("SELECT * FROM projects")

    result = cursor.fetchall()
    return result


@app.put("/projects/{project_id}")
def update_project(project_id: int, project: Project):

    query = """
    UPDATE projects
    SET
        project_name=%s,
        description=%s,
        status=%s,
        priority=%s,
        start_date=%s,
        end_date=%s,
        project_manager=%s,
        team_members=%s,
        budget=%s,
        progress=%s,
        technology_stack=%s,
        client_name=%s,
        created_at=%s
    WHERE project_id=%s
    """

    values = (
        project.project_name,
        project.description,
        project.status,
        project.priority,
        project.start_date,
        project.end_date,
        project.project_manager,
        project.team_members,
        project.budget,
        project.progress,
        project.technology_stack,
        project.client_name,
        project.created_at,
        project_id
    )

    cursor.execute(query, values)
    db.commit()

    return {
        "message": "Project Updated Successfully"
    }


@app.delete("/projects/{project_id}")
def delete_project(project_id: int):

    query = "DELETE FROM projects WHERE project_id = %s"

    cursor.execute(query, (project_id,))
    db.commit()

    return {
        "message": "Project Deleted Successfully"
    }



# =====================================
# Task APIs
# =====================================
@app.post("/tasks")
def create_task(task: Task):

    query = """
    INSERT INTO tasks
    (
        task_id,
        project_id,
        task_name,
        description,
        assigned_to,
        priority,
        status,
        start_date,
        due_date,
        estimated_hours,
        actual_hours,
        progress,
        created_at
    )
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """

    values = (
        task.task_id,
        task.project_id,
        task.task_name,
        task.description,
        task.assigned_to,
        task.priority,
        task.status,
        task.start_date,
        task.due_date,
        task.estimated_hours,
        task.actual_hours,
        task.progress,
        task.created_at
    )

    cursor.execute(query, values)
    db.commit()

    return {
        "message": "Task Stored In MySQL Successfully"
    }


@app.get("/tasks")
def get_tasks():

    cursor.execute("SELECT * FROM tasks")

    result = cursor.fetchall()

    return result
@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: Task):

    query = """
    UPDATE tasks
    SET
        project_id=%s,
        task_name=%s,
        description=%s,
        assigned_to=%s,
        priority=%s,
        status=%s,
        start_date=%s,
        due_date=%s,
        estimated_hours=%s,
        actual_hours=%s,
        progress=%s,
        created_at=%s
    WHERE task_id=%s
    """

    values = (
        task.project_id,
        task.task_name,
        task.description,
        task.assigned_to,
        task.priority,
        task.status,
        task.start_date,
        task.due_date,
        task.estimated_hours,
        task.actual_hours,
        task.progress,
        task.created_at,
        task_id
    )

    cursor.execute(query, values)
    db.commit()

    return {
        "message": "Task Updated Successfully"
    }
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):

    query = "DELETE FROM tasks WHERE task_id = %s"

    cursor.execute(query, (task_id,))
    db.commit()

    return {
        "message": "Task Deleted Successfully"
    }

# =====================================
# User APIs
# =====================================
@app.post("/users")
def create_user(user: User):

    query = """
    INSERT INTO users
    (
        user_id,
        name,
        email,
        role,
        phone,
        department,
        status,
        created_at,
        password
    )
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """

    values = (
        user.user_id,
        user.name,
        user.email,
        user.role,
        user.phone,
        user.department,
        user.status,
        user.created_at,
        user.password
    )

    cursor.execute(query, values)
    db.commit()

    return {
        "message": "User Stored In MySQL Successfully"
    }


@app.get("/users")
def get_users():

    cursor.execute("SELECT * FROM users")

    result = cursor.fetchall()

    return result
@app.put("/users/{user_id}")
def update_user(user_id: int, user: User):

    query = """
    UPDATE users
    SET
        name=%s,
        email=%s,
        role=%s,
        phone=%s,
        department=%s,
        status=%s,
        created_at=%s,
        password=%s
    WHERE user_id=%s
    """

    values = (
        user.name,
        user.email,
        user.role,
        user.phone,
        user.department,
        user.status,
        user.created_at,
        user.password,
        user_id
    )

    cursor.execute(query, values)
    db.commit()

    return {
        "message": "User Updated Successfully"
    }
@app.delete("/users/{user_id}")
def delete_user(user_id: int):

    query = "DELETE FROM users WHERE user_id = %s"

    cursor.execute(query, (user_id,))
    db.commit()

    return {
        "message": "User Deleted Successfully"
    }

# =====================================
# Sprint APIs
# =====================================
@app.post("/sprints")
def create_sprint(sprint: Sprint):

    query = """
    INSERT INTO sprints
    (
        sprint_id,
        project_id,
        sprint_name,
        goal,
        start_date,
        end_date,
        status,
        progress,
        created_at
    )
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """

    values = (
        sprint.sprint_id,
        sprint.project_id,
        sprint.sprint_name,
        sprint.goal,
        sprint.start_date,
        sprint.end_date,
        sprint.status,
        sprint.progress,
        sprint.created_at
    )

    cursor.execute(query, values)
    db.commit()

    return {
        "message": "Sprint Stored In MySQL Successfully"
    }


@app.get("/sprints")
def get_sprints():

    cursor.execute("SELECT * FROM sprints")

    result = cursor.fetchall()

    return result


@app.put("/sprints/{sprint_id}")
def update_sprint(sprint_id: int, sprint: Sprint):

    query = """
    UPDATE sprints
    SET
        project_id=%s,
        sprint_name=%s,
        goal=%s,
        start_date=%s,
        end_date=%s,
        status=%s,
        progress=%s,
        created_at=%s
    WHERE sprint_id=%s
    """

    values = (
        sprint.project_id,
        sprint.sprint_name,
        sprint.goal,
        sprint.start_date,
        sprint.end_date,
        sprint.status,
        sprint.progress,
        sprint.created_at,
        sprint_id
    )

    cursor.execute(query, values)
    db.commit()

    return {
        "message": "Sprint Updated Successfully"
    }
@app.delete("/sprints/{sprint_id}")
def delete_sprint(sprint_id: int):

    query = "DELETE FROM sprints WHERE sprint_id = %s"

    cursor.execute(query, (sprint_id,))
    db.commit()

    return {
        "message": "Sprint Deleted Successfully"
    }
# =====================================
# Dashboard API
# =====================================
@app.get("/dashboard")
def dashboard():

    cursor.execute("SELECT COUNT(*) FROM projects")
    total_projects = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM tasks")
    total_tasks = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM users")
    total_users = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM sprints")
    total_sprints = cursor.fetchone()[0]

    return {
        "total_projects": total_projects,
        "total_tasks": total_tasks,
        "total_users": total_users,
        "total_sprints": total_sprints
    }
@app.get("/project-summary")
def project_summary():

    cursor.execute(
        "SELECT COUNT(*) FROM projects WHERE status='Completed'"
    )
    completed_projects = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM projects WHERE status='Active'"
    )
    active_projects = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM projects WHERE priority='High'"
    )
    high_priority_projects = cursor.fetchone()[0]

    return {
        "completed_projects": completed_projects,
        "active_projects": active_projects,
        "high_priority_projects": high_priority_projects
    }
@app.get("/task-summary")
def task_summary():

    cursor.execute(
        "SELECT COUNT(*) FROM tasks WHERE status='Completed'"
    )
    completed_tasks = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM tasks WHERE status='In Progress'"
    )
    in_progress_tasks = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM tasks WHERE priority='High'"
    )
    high_priority_tasks = cursor.fetchone()[0]

    return {
        "completed_tasks": completed_tasks,
        "in_progress_tasks": in_progress_tasks,
        "high_priority_tasks": high_priority_tasks
    }
@app.get("/user-summary")
def user_summary():

    cursor.execute(
        "SELECT COUNT(*) FROM users WHERE status='Active'"
    )
    active_users = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM users WHERE department='Development'"
    )
    development_users = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM users WHERE role='Project Manager'"
    )
    project_managers = cursor.fetchone()[0]

    return {
        "active_users": active_users,
        "development_users": development_users,
        "project_managers": project_managers
    }
@app.get("/sprint-summary")
def sprint_summary():

    cursor.execute(
        "SELECT COUNT(*) FROM sprints WHERE status='Completed'"
    )
    completed_sprints = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM sprints WHERE status='In Progress'"
    )
    active_sprints = cursor.fetchone()[0]

    return {
        "completed_sprints": completed_sprints,
        "active_sprints": active_sprints
    }
@app.get("/projects/{project_id}")
def get_project_by_id(project_id: int):

    query = "SELECT * FROM projects WHERE project_id = %s"

    cursor.execute(query, (project_id,))

    result = cursor.fetchone()

    return result
@app.get("/tasks/{task_id}")
def get_task_by_id(task_id: int):

    query = "SELECT * FROM tasks WHERE task_id = %s"

    cursor.execute(query, (task_id,))

    result = cursor.fetchone()

    return result
@app.get("/users/{user_id}")
def get_user_by_id(user_id: int):

    query = "SELECT * FROM users WHERE user_id = %s"

    cursor.execute(query, (user_id,))

    result = cursor.fetchone()

    return result
@app.get("/sprints/{sprint_id}")
def get_sprint_by_id(sprint_id: int):

    query = "SELECT * FROM sprints WHERE sprint_id = %s"

    cursor.execute(query, (sprint_id,))

    result = cursor.fetchone()

    return result
@app.post("/estimate-task")
def estimate_task(task: TaskEstimate):

    if task.complexity.lower() == "low":
        hours = 8

    elif task.complexity.lower() == "medium":
        hours = 16

    elif task.complexity.lower() == "high":
        hours = 40

    else:
        return {
            "message": "Invalid Complexity"
        }

    return {
        "complexity": task.complexity,
        "estimated_hours": hours
    }
@app.post("/risk-analysis")
def risk_analysis(data: RiskAnalysis):

    if data.deadline_days < 7:
        risk = "High"

    elif data.team_size < 3:
        risk = "Medium"

    elif data.budget < 50000:
        risk = "Medium"

    else:
        risk = "Low"

    return {
        "risk_level": risk
    }
@app.post("/workload-distribution")
def workload_distribution(data: WorkloadDistribution):

    tasks_per_member = data.total_tasks / data.team_members

    return {
        "total_tasks": data.total_tasks,
        "team_members": data.team_members,
        "tasks_per_member": tasks_per_member
    }
@app.post("/project-tracking")
def project_tracking(data: ProjectTracking):

    progress = (data.completed_tasks / data.total_tasks) * 100

    return {
        "total_tasks": data.total_tasks,
        "completed_tasks": data.completed_tasks,
        "progress_percentage": round(progress, 2)
    }

# =====================================
# Login API
# =====================================
@app.post("/login")
def login(login_data: Login):

    query = """
    SELECT * FROM users
    WHERE email=%s AND password=%s
    """

    values = (
        login_data.email,
        login_data.password
    )

    cursor.execute(query, values)

    user = cursor.fetchone()

    if user:
        token = create_access_token(
            {"sub": login_data.email}
        )

        return {
            "message": "Login Successful",
            "access_token": token
        }

    return {
        "message": "Invalid Email Or Password"
    }
@app.get("/verify-token")
def verify_token(token: str):

    payload = jwt.decode(
        token,
        SECRET_KEY,
        algorithms=[ALGORITHM]
    )

    return {
        "message": "Token Valid",
        "payload": payload
    }
