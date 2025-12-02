from typing import List, Optional
from enum import IntEnum

from fastapi import FastAPI, HTTPException       #Импортируем HTTPException для вызова ошибок
from pydantic import BaseModel, Field


api = FastAPI()


class Priority(IntEnum):
    LOW = 3
    MEDIUM = 2
    HIGH = 1

class TodoBase(BaseModel):
    todo_name: str = Field(..., min_length=3, max_length=512, description='Название задачи')
    todo_description: str = Field(..., description='Описание задачи')
    priority: Priority = Field(default=Priority.LOW, description='Приоритет задачи')

class TodoCreate(TodoBase):
    pass

class Todo(TodoBase):
    todo_id: int = Field(..., description='Уникальный идентификатор задачи')

class TodoUpdate(BaseModel):
    todo_name: Optional[str] = Field(None, min_length=3, max_length=512, description='Название задачи')
    todo_description: Optional[str] = Field(None, description='Описание задачи')
    priority: Optional[Priority] = Field(None, description='Приоритет задачи')






all_todos = [
    Todo(todo_id=1, todo_name='Уборка дома', todo_description='Тщательно убраться в доме', priority=Priority.HIGH),
    Todo(todo_id=2, todo_name='Спорт', todo_description='Сходить в зал для физкультуры', priority=Priority.MEDIUM),
    Todo(todo_id=3, todo_name='Чтение', todo_description='Прочитать 5 главу книги', priority=Priority.LOW),
    Todo(todo_id=4, todo_name='Работа', todo_description='Закончить проектную документацию', priority=Priority.MEDIUM),
    Todo(todo_id=5, todo_name='Учеба', todo_description='Подготовка к экзаменам', priority=Priority.LOW),

]


@api.get('/todos/{todo_id}', response_model=Todo)
def get_todo(todo_id: int):
    for todo in all_todos:
        if todo.todo_id == todo_id:
            return todo

    return HTTPException(status_code=404, detail='Задача не найдена')


@api.get('/todos', response_model=List[Todo])
def get_todos(first_n: int = None):
    if first_n:
        return all_todos[:first_n]
    else:
        return all_todos


@api.post('/todos', response_model=Todo)
def create_todo(todo: TodoCreate):
    new_todo_id = max(todo.todo_id for todo in all_todos) + 1

    new_todo = Todo(todo_id = new_todo_id,
                    todo_name = todo.todo_name,
                    todo_description = todo.todo_description,
                    priority = todo.priority)

    all_todos.append(new_todo)

    return new_todo


@api.put('/todos/{todo_id}', response_model=Todo)
def update_todo(todo_id: int, updated_todo: TodoUpdate):
    for todo in all_todos:
        if todo.todo_id == todo_id:
            if updated_todo.todo_name is not None:
                todo.todo_name = updated_todo.todo_name
            if updated_todo.description is not None:
                todo.todo_description = updated_todo.todo_description
            if updated_todo.priority is not None:
                todo.priority = updated_todo.priority
            return todo

    return HTTPException(status_code=404, detail='Задача не найдена')


@api.delete('/todos/{todo_id}', response_model=Todo)
def delete_todo(todo_id: int):
    for index, todo in enumerate(all_todos):
        if todo.todo_id == todo_id:
            deleted_todo = all_todos.pop(index)
            return deleted_todo

    return HTTPException(status_code=404, detail='Задача не найдена')