from pydantic import BaseModel

class EstudanteBase(BaseModel):
    nome: str
    idade: int
    
class CriarEstudante(EstudanteBase):
    pass

class RespostaEstudante(EstudanteBase):
    id: int
    class Config:
        from_attributes = True
        

        
class MatriculaBase(BaseModel):
    estudante_id: int
    nome_disciplina: str
    
class CriarMatricula(MatriculaBase):
    pass

class RespostaMatricula(MatriculaBase):
    id: int
    class Config:
        from_attributes = True