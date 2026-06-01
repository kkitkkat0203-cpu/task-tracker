import argparse
import db


def cmd_add(args):
    task_id = db.add_task(args.title)
    print(f"Added task #{task_id}: {args.title}")


def cmd_list(args):
    tasks = db.list_tasks()
    if not tasks:
        print("No tasks found.")
        return
    print(f"{'ID':<5} {'STATUS':<10} {'TITLE':<40} {'CREATED'}")
    print("-" * 75)
    for task_id, title, status, created_at in tasks:
        mark = "X" if status == "done" else " "
        print(f"{task_id:<5} [{mark}] {status:<8} {title:<40} {created_at.strftime('%Y-%m-%d %H:%M')}")


def cmd_complete(args):
    affected = db.complete_task(args.id)
    if affected:
        print(f"Task #{args.id} marked as done.")
    else:
        print(f"Task #{args.id} not found.")


def cmd_delete(args):
    affected = db.delete_task(args.id)
    if affected:
        print(f"Task #{args.id} deleted.")
    else:
        print(f"Task #{args.id} not found.")


parser = argparse.ArgumentParser(description="Task Tracker CLI")
subparsers = parser.add_subparsers(dest="command")

add_parser = subparsers.add_parser("add", help="Add a new task")
add_parser.add_argument("title", type=str, help="Task title")

subparsers.add_parser("list", help="List all tasks")

complete_parser = subparsers.add_parser("complete", help="Mark a task as done")
complete_parser.add_argument("id", type=int, help="Task ID")

delete_parser = subparsers.add_parser("delete", help="Delete a task")
delete_parser.add_argument("id", type=int, help="Task ID")

args = parser.parse_args()

if args.command == "add":
    cmd_add(args)
elif args.command == "list":
    cmd_list(args)
elif args.command == "complete":
    cmd_complete(args)
elif args.command == "delete":
    cmd_delete(args)
else:
    parser.print_help()
