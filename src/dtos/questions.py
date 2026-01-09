# from datetime import datetime
# from typing import Optional, List, Self
#
# from pydantic import Field, model_validator
#
# from src.dtos.base import BaseDTO, IDMixin, TimestampMixin
#
# class PollOptionCreateRequest(BaseDTO):
#     text: str = Field(
#         ...,
#         min_length=1,
#         max_length=255,
#     )
#
# class PollCreateRequest(BaseDTO):
#     title: str = Field(
#         ...,
#         min_length=1,
#         max_length=255,
#     )
#     description: Optional[str] = None
#     start_date: datetime
#     end_date: Optional[datetime] = None
#     is_active: bool = True
#     is_anonymous: bool = True
#     category_id: int
#     options: List[PollOptionCreateRequest] = Field(
#         ...,
#         min_length=2,
#     )
#
#     @model_validator(mode='after')
#     def validate_end_date(self) -> Self:
#         if self.end_date is not None and self.end_date <= self.start_date:
#             raise ValueError("Дата окончания должна быть позже даты начала")
#         return self
#
# class PollUpdateRequest(BaseDTO):
#     title: Optional[str]
#     description: Optional[str]
#     start_date: Optional[datetime]
#     end_date: Optional[datetime]
#     is_active: Optional[bool]
#     is_anonymous: Optional[bool]
#     category_id: Optional[int]
#
#     @model_validator(mode='after')
#     def validate_end_date(self) -> Self:
#         if self.end_date is not None and self.start_date is not None:
#             if self.end_date <= self.start_date:
#                 raise ValueError("Дата окончания должна быть позже даты начала")
#         return self
#
# class PollOptionResponse(IDMixin, TimestampMixin):
#     poll_id: int = Field(
#         ...,
#         gt=0,
#     )
#     text: str
#
# class PollResponse(IDMixin, TimestampMixin):
#     title: str
#     description: Optional[str] = None
#     start_date: datetime
#     end_date: Optional[datetime] = None
#     is_active: bool = True
#     is_anonymous: bool = True
#     category_id: int
#     options: List[PollOptionResponse] = Field(
#         default_factory=list,
#     )


from datetime import datetime
from typing import Optional, List, Self

from pydantic import Field, model_validator, ConfigDict

from src.dtos.base import BaseDTO, IDMixin


class CategoryBase(BaseDTO):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str


class PollOptionCreateRequest(BaseDTO):
    text: str = Field(..., min_length=1, max_length=255)


class PollCreateRequest(BaseDTO):
    title: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    start_date: datetime
    end_date: Optional[datetime] = None
    is_active: bool = True
    is_anonymous: bool = True
    category_id: int

    options: List[PollOptionCreateRequest] = Field(..., min_length=2)

    @model_validator(mode="after")
    def validate_end_date(self) -> Self:
        if self.end_date is not None and self.end_date <= self.start_date:
            raise ValueError("Дата окончания должна быть позже даты начала")
        return self


class PollUpdateRequest(BaseDTO):
    title: Optional[str] = None
    description: Optional[str] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    is_active: Optional[bool] = None
    is_anonymous: Optional[bool] = None
    category_id: Optional[int] = None

    @model_validator(mode="after")
    def validate_end_date(self) -> Self:
        if self.end_date and self.start_date and self.end_date <= self.start_date:
            raise ValueError("Дата окончания должна быть позже даты начала")
        return self


class PollOptionResponse(IDMixin):
    model_config = ConfigDict(from_attributes=True)
    poll_id: int
    text: str


class PollResponse(IDMixin):
    model_config = ConfigDict(from_attributes=True)

    title: str
    description: Optional[str] = None
    start_date: datetime
    end_date: Optional[datetime] = None
    is_active: bool
    is_anonymous: bool
    category_id: int

    category: Optional[CategoryBase] = None
    options: List[PollOptionResponse] = Field(default_factory=list)


