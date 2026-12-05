from pydantic import BaseModel, ConfigDict, Field

# Base Schema 
class CollegeBase(BaseModel):
    college_name : str | None=Field(
        default=None, 
        max_length=150
    )

# CRUD schemas
class CollegeCreate(CollegeBase): 
    college_code : str = Field(
        min_length=1, 
        max_length=10
    )

class CollegeUpdate(BaseModel):
    college_code : str | None = Field(
        default=None,
        min_length=1,
        max_length=10
    )

    college_name: str | None = Field(
        default=None,
        max_length=150
    )

class CollegeResponse(CollegeBase): 
    college_code : str
    college_name : str | None 

    model_config=ConfigDict(from_attributes=True)