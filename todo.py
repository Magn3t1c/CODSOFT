import json
import os
from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt

TASKS_FILE = "tasks.json"

console = Console()

def load_tasks():
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r") as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=2)

def show_tasks(tasks):
    table = Table(title="📝 Your To-Do List", style="bold magenta")
    table.add_column("ID", style="cyan", justify="right")
    table.add_column("Task", style="white")
    table.add_column("Status", style="green")

    for i, t in enumerate(tasks):
        status = "[green]✓ Completed" if t["done"] else "[yellow]⏳ Pending"
        table.add_row(str(i + 1), t["task"], status)
    console.print(table)

def add_task(tasks):
    task = Prompt.ask("Enter your new task")
    tasks.append({"task": task, "done": False})
    save_tasks(tasks)
    console.print("[bold green]Task added![/bold green]")

def complete_task(tasks):
    show_tasks(tasks)
    idx = Prompt.ask("Enter the ID of the task to mark as completed", default="1")
    try:
        idx = int(idx) - 1
        if 0 <= idx < len(tasks):
            tasks[idx]["done"] = True
            save_tasks(tasks)
            console.print("[bold blue]Task marked as completed![/bold blue]")
        else:
            console.print("[bold red]Invalid ID![/bold red]")
    except ValueError:
        console.print("[bold red]Invalid input![/bold red]")

def clear_tasks():
    if os.path.exists(TASKS_FILE):
        os.remove(TASKS_FILE)
    console.print("[bold magenta]All tasks cleared![/bold magenta]")

def remove_task(tasks):
    show_tasks(tasks)
    idx = Prompt.ask("Enter the ID of the task to remove", default="1")
    try:
        idx = int(idx) - 1
        if 0 <= idx < len(tasks):
            removed = tasks.pop(idx)
            save_tasks(tasks)
            console.print(f"[bold red]Removed task:[/bold red] {removed['task']}")
        else:
            console.print("[bold red]Invalid ID![/bold red]")
    except ValueError:
        console.print("[bold red]Invalid input![/bold red]")

def main():
    tasks = load_tasks()
    while True:
        console.print("\n[bold yellow]Options: add, complete, remove, show, clear, quit[/bold yellow]")
        cmd = Prompt.ask("What do you want to do?").strip().lower()
        if cmd in ("add", "a"):
            add_task(tasks)
        elif cmd in ("complete", "c"):
            complete_task(tasks)
        elif cmd in ("show", "s"):
            show_tasks(tasks)
        elif cmd in ("remove", "r"):
            remove_task(tasks)
        elif cmd == "clear":
            clear_tasks()
            tasks = []
        elif cmd in ("quit", "q", "exit"):
            console.print("[bold magenta]Goodbye![/bold magenta]")
            break
        else:
            console.print("[red]Unknown command.[/red]")

if __name__ == "__main__":
    main()