import database

from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException

from pydantic import BaseModel, Field

@asynccontextmanager
async def lifespan(app: FastAPI):
    database.create_table()

    yield


app = FastAPI(lifespan=lifespan)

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




@app.post("/todos", status_code=201)
def create_todo(todo: TodoCreate):
    todo_id = database.add_todo(
        todo.title,
        todo.completed
    )

    new_todo = {
        "id": todo_id,
        "title": todo.title,
        "completed": todo.completed
    }


    return new_todo

@app.get("/todos")
def get_todos():
    todo_items = database.get_all_todos()

    return {
        "count": len(todo_items),
        "items": todo_items
    }

@app.get("/todos/{todo_id}")
def get_todo(todo_id: int):
    todo = database.get_todo_by_id(todo_id)

    if todo is None:
        raise HTTPException(
            status_code=404,
            detail="待办事项不存在"
        )

    return todo

@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, todo_data: TodoCreate):
    updated = database.update_todo(
        todo_id,
        todo_data.title,
        todo_data.completed
    )

    if not updated:
        raise HTTPException(
            status_code=404,
            detail="待办事项不存在"
        )

    return database.get_todo_by_id(todo_id)

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    todo = database.get_todo_by_id(todo_id)

    if todo is None:
        raise HTTPException(
            status_code=404,
            detail="待办事项不存在"
        )

    database.delete_todo(todo_id)

    return {
        "message": "待办事项已删除",
        "deleted": todo
    }

@app.get("/todo-count")
def get_todo_count():
    return {
        "count": database.count_todos()
    }