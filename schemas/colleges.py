from pydantic import BaseModel, ConfigDict, Field

class CollegeBase(BaseModel):
    college_code: str = Field(min_length=1, max_length=10)
    college_name: str | None = Field(default=None, max_length=150)

    model_config = ConfigDict(extra="forbid")

class CollegeCreate(CollegeBase):
    pass

class CollegeUpdate(BaseModel):
    college_code: str | None = Field(default=None, min_length=1, max_length=10)
    college_name: str | None = Field(default=None, max_length=150)

    model_config = ConfigDict(extra="forbid")

class CollegeResponse(BaseModel):
    college_code: str
    college_name: str | None = None

    model_config = ConfigDict(from_attributes=True, extra="forbid")
