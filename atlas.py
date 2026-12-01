# Baseline atlas.py before fix
TASKS = [
    {"title": "Read brief", "done": True},
    {"title": "Write plan", "done": False},
    {"title": "Ask reviewer", "done": False},
]

def select_tasks(tasks, mode="all"):
    return list(tasks)
