from pydantic import BaseModel
from typing import Optional


class TarefaCreate(BaseModel):
    titulo: str
    descricao: Optional[str] = None


class TarefaResponse(BaseModel):
    id: int
    titulo: str
    descricao: Optional[str]
    concluida: bool

    class Config:
        from_attributes = True