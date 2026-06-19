from pydantic import BaseModel


class Project(BaseModel):
    project_id: int
    project_name: str
    description: str
    status: str
    priority: str
    start_date: str
    end_date: str
    project_manager: str
    team_members: int
    budget: float
    progress: int
    technology_stack: str
    client_name: str
    created_at: str


class Task(BaseModel):
    task_id: int
    project_id: int
    task_name: str
    description: str
    assigned_to: str
    priority: str
    status: str
    start_date: str
    due_date: str
    estimated_hours: int
    actual_hours: int
    progress: int
    created_at: str


class User(BaseModel):
    user_id: int
    name: str
    email: str
    role: str
    phone: str
    department: str
    status: str
    created_at: str
    password: str


class Sprint(BaseModel):
    sprint_id: int
    project_id: int
    sprint_name: str
    goal: str
    start_date: str
    end_date: str
    status: str
    progress: int
    created_at: str


class Login(BaseModel):
    email: str
    password: str

class TaskEstimate(BaseModel):
    complexity: str

class RiskAnalysis(BaseModel):
    budget: int
    team_size: int
    deadline_days: int

class WorkloadDistribution(BaseModel):
    total_tasks: int
    team_members: int

class ProjectTracking(BaseModel):
    total_tasks: int
    completed_tasks: int
