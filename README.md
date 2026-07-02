# FastAPI Todo API

一个使用 FastAPI 开发的待办事项 REST API 学习项目，包含完整的 CRUD 接口、Pydantic 数据校验和 pytest 自动化测试。

## 项目功能

- 创建待办事项
- 查询全部待办事项
- 根据 ID 查询单条待办事项
- 修改待办事项
- 删除待办事项
- 查询待办事项数量
- 校验标题长度
- 为不存在的数据返回 `404`
- 使用 pytest 自动测试接口
- 使用独立 ID 计数器避免删除后出现重复 ID

## 技术栈

- Python 3.10
- FastAPI
- Pydantic
- pytest
- FastAPI TestClient

## API 接口

| 请求方法 | 路径 | 作用 |
| --- | --- | --- |
| `GET` | `/` | 检查服务是否运行 |
| `GET` | `/hello/{name}` | 路径参数示例 |
| `GET` | `/search?keyword=...` | 查询参数示例 |
| `POST` | `/todos` | 创建待办事项 |
| `GET` | `/todos` | 查询全部待办事项 |
| `GET` | `/todos/{todo_id}` | 查询单条待办事项 |
| `PUT` | `/todos/{todo_id}` | 修改待办事项 |
| `DELETE` | `/todos/{todo_id}` | 删除待办事项 |
| `GET` | `/todo-count` | 查询待办事项数量 |

## 项目结构

```text
week04-fastapi-todo-api/
|-- main.py            # FastAPI 应用和接口代码
|-- test_main.py       # pytest 自动化测试
|-- requirements.txt   # Python 依赖及版本
|-- .gitignore         # Git 忽略规则
`-- README.md          # 项目说明
```

## 安装与运行

### 1. 创建虚拟环境

```bat
python -m venv .venv
```

### 2. 激活虚拟环境

```bat
.venv\Scripts\activate
```

### 3. 安装依赖

```bat
python -m pip install -r requirements.txt
```

### 4. 启动开发服务器

```bat
fastapi dev main.py
```

启动后可以访问：

- API 文档：`http://127.0.0.1:8000/docs`
- 服务地址：`http://127.0.0.1:8000`

## 运行测试

不需要启动 FastAPI 服务器，直接运行：

```bat
python -m pytest -v
```

当前测试覆盖：

- 首页响应
- 创建待办事项
- 空标题 `422` 校验
- 不存在数据的 `404` 响应
- 创建后查询
- 修改待办事项
- 删除待办事项
- 删除后 ID 不重复

## 当前限制

项目目前使用 Python 列表保存数据，因此关闭或重启服务器后数据会丢失。下一阶段将使用 SQLite 实现持久化存储。

## 学习目标

通过这个项目练习：

- REST API 和 CRUD
- 路径参数、查询参数和请求体
- HTTP 状态码
- Pydantic 数据校验
- FastAPI 异常处理
- pytest 和 TestClient
- 测试隔离与回归测试

