from pydantic import BaseModel, ConfigDict, EmailStr,Field,field_validator,computed_field
# pydantic model for student data validation
class StudentCreate(BaseModel):
    id: str = Field(..., examples=["S001"])
    name: str = Field(..., min_length=2, max_length=50)
    age: int = Field(..., gt=1, le=100)
    course: str = Field(..., max_length=50)
    marks: int = Field(..., ge=0, le=100)
    email: EmailStr = Field(..., examples=["student@example.com"])
    
    @field_validator("name")
    @classmethod
    def nameChecker(cls, value):
    # Add this check for optional fields 👇
        if value is None:
            return value
        
        if not value.replace(" ", "").isalpha():
            raise ValueError("Name must contain alphabets and spaces only")
    
        return value.title()

    
# pydantic model for student data validation
class StudentUpDate(BaseModel):
    id: str | None = Field(None, examples=["S001"])
    name: str | None = Field(None, min_length=2, max_length=50)
    age: int | None = Field(None, gt=1, le=100)
    course: str | None = Field(None, max_length=50)
    marks: int | None = Field(None, ge=0, le=100)
    email: EmailStr | None = Field(None, examples=["student@example.com"])
    
    @field_validator("name")
    @classmethod
    def nameChecker(cls, value):
    # Add this check for optional fields 
        if value is None:
            return value
        
        if not value.replace(" ", "").isalpha():
            raise ValueError("Name must contain alphabets and spaces only")
    
        return value.title()
    
    
class StudentsResponse(StudentCreate):
    model_config = ConfigDict(from_attributes=True)
    
    @computed_field
    @property
    
    def grade(self)->str:
        if self.marks >= 90:
            return "A+"
        elif self.marks >= 80:
            return "A"
        elif self.marks >= 70:
            return "B"
        elif self.marks >= 60:
            return "C"
        else:
            return "F"
