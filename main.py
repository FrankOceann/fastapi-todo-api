from fastapi import FastAPI, HTTPException

from pydantic import BaseModel, Field

app = FastAPI()

@app.get("/")
def read_root():
    return {
        "message": "Hello FastAPI"
    }

@app.get("/hello/{name}")
def say_hello(name: str):
    return {
        "message": f"你好，{name}"
    }

@app.get("/search")
def search(keyword: str):
    return {
        "keyword": keyword,
        "message": f"正在搜索：{keyword}"
    }

class TodoCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    completed: bool = False


todos = []
next_todo_id = 1

@app.post("/todos", status_code=201)
def create_todo(todo: TodoCreate):
    global next_todo_id
    new_todo = {
        "id": next_todo_id,
        "title": todo.title,
        "completed": todo.completed
    }

    todos.append(new_todo)
    next_todo_id += 1

    return new_todo

@app.get("/todos")
def get_todos():
    return {
        "count": len(todos),
        "items": todos
    }

@app.get("/todos/{todo_id}")
def get_todo(todo_id: int):
    for todo in todos:
        if todo["id"] == todo_id:
            return todo

    raise HTTPException(
        status_code=404,
        detail="待办事项不存在"
    )

@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, todo_data: TodoCreate):
    for todo in todos:
        if todo["id"] == todo_id:
            todo["title"] = todo_data.title
            todo["completed"] = todo_data.completed

            return todo

    raise HTTPException(
        status_code=404,
        detail="待办事项不存在"
    )

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    for todo in todos:
        if todo["id"] == todo_id:
            todos.remove(todo)

            return {
                "message": "待办事项已删除",
                "deleted": todo
            }

    raise HTTPException(
        status_code=404,
        detail="待办事项不存在"
    )

@app.get("/todo-count")
def get_todo_count():
    return {
        "count": len(todos)
    }