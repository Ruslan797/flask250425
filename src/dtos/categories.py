from pydantic import BaseModel, Field, ConfigDict

class CategoryBaseDTO(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)

class CategoryCreateRequest(CategoryBaseDTO):
    pass

class CategoryResponseDTO(CategoryBaseDTO):
    id: int
    model_config = ConfigDict(from_attributes=True)

