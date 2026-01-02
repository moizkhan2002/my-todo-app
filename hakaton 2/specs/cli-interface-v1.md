# CLI Interface Specification - Todo Application

## Commands

### Add Task
```
add "task title" "optional description"
```
- Adds a new task with the given title and optional description
- Returns confirmation with the new task ID

### View Tasks
```
view
```
- Lists all tasks with their ID, title, description, and completion status
- Shows completion status as ✅ for completed tasks and ⬜ for incomplete tasks

### Update Task
```
update id "new title" "optional new description"
```
- Updates the title and description of the task with the given ID
- Returns confirmation or error if task not found

### Delete Task
```
delete id
```
- Deletes the task with the given ID
- Returns confirmation or error if task not found

### Mark Complete/Incomplete
```
complete id
```
- Toggles the completion status of the task with the given ID
- If the task is incomplete, marks it as complete
- If the task is complete, marks it as incomplete
- Returns confirmation of the new status

### Help
```
help
```
- Displays available commands and their usage

### Exit
```
exit
```
- Exits the application

## Error Handling
- Invalid commands show an error message and list available commands
- Invalid task IDs show an appropriate error message
- Missing required arguments show usage instructions