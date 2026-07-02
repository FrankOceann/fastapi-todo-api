import pytest
import main

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

@pytest.fixture(autouse=True)
def reset_data():
    main.todos.clear()
    main.next_todo_id = 1



def test_read_root():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Hello FastAPI"
    }

def test_create_todo():
    response = client.post(
        "/todos",
        json={
            "title": "学习自动化测试",
            "completed": False
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert "id" in data
    assert data["title"] == "学习自动化测试"
    assert data["completed"] is False

def test_create_todo_with_empty_title():
    response = client.post(
        "/todos",
        json={
            "title": "",
            "completed": False
        }
    )

    assert response.status_code == 422

def test_get_nonexistent_todo():
    response = client.get("/todos/99999")

    assert response.status_code == 404
    assert response.json() == {
        "detail": "待办事项不存在"
    }

def test_get_todos_after_create():
    client.post(
        "/todos",
        json={
            "title": "查询测试任务",
            "completed": False
        }
    )

    response = client.get("/todos")

    assert response.status_code == 200

    data = response.json()

    assert data["count"] == 1
    assert len(data["items"]) == 1
    assert data["items"][0]["title"] == "查询测试任务"

def test_update_todo():
    create_response = client.post(
        "/todos",
        json={
            "title": "修改前",
            "completed": False
        }
    )

    todo_id = create_response.json()["id"]

    response = client.put(
        f"/todos/{todo_id}",
        json={
            "title": "修改后",
            "completed": True
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["title"] == "修改后"
    assert data["completed"] is True

def test_delete_todo():
    create_response = client.post(
        "/todos",
        json={
            "title": "准备删除",
            "completed": False
        }
    )

    todo_id = create_response.json()["id"]

    delete_response = client.delete(f"/todos/{todo_id}")

    assert delete_response.status_code == 200
    assert delete_response.json()["deleted"]["id"] == todo_id

    get_response = client.get(f"/todos/{todo_id}")

    assert get_response.status_code == 404

def test_id_does_not_repeat_after_delete():
    first = client.post(
        "/todos",
        json={"title": "第一条", "completed": False}
    ).json()

    second = client.post(
        "/todos",
        json={"title": "第二条", "completed": False}
    ).json()

    client.delete(f"/todos/{first['id']}")

    third = client.post(
        "/todos",
        json={"title": "第三条", "completed": False}
    ).json()

    assert first["id"] == 1
    assert second["id"] == 2
    assert third["id"] == 3