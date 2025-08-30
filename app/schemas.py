from pydantic import BaseModel

# Task schemas
class TaskBase(BaseModel):
    title: str
    description: str | None = None
    category: str = "daily"

class TaskCreate(TaskBase):
    pass

class TaskResponse(TaskBase):
    id: int
    completed: bool

    class Config:
        orm_mode = True

# Message schemas
class MessageBase(BaseModel):
    sender_role: str
    content: str

class MessageCreate(MessageBase):
    pass

class MessageResponse(MessageBase):
    id: int

    class Config:
        orm_mode = True
