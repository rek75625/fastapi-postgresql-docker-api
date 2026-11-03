import os
from dotenv import load_dotenv
from sqlalchemy import create_engine,text,Column,Integer,String
from sqlalchemy.orm import sessionmaker,DeclarativeBase
from pydantic import BaseModel, EmailStr,Field,field_validator


# load environment variables from .env file
load_dotenv() 
DATABASE_URL = os.getenv("DATABASE_URL")
print(DATABASE_URL)

# create a database engine
engine = create_engine(DATABASE_URL)
with engine.connect() as connection:
    result = connection.execute(text("Select version()")).scalar()
    print(result.split(",")[0])
    

# create a base class for declarative models
class Base(DeclarativeBase):
    pass

class StudentDB(Base):
    __tablename__ = "students"
    id = Column(String, primary_key=True)
    name = Column(String(50), nullable=True)
    age = Column(Integer, nullable=True)
    course = Column(String(50), nullable=True)
    marks = Column(Integer, nullable=True)
    email = Column(String, unique=True, nullable=True)
    

Base.metadata.create_all(bind=engine)

# Creation of SessionLocal class to manage database sessions
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# pydantic model for student data validation
class StudentCreateModel(BaseModel):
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
class StudentUpdateModel(BaseModel):
    id: str | None = Field(None, examples=["S001"])
    name: str | None = Field(None, min_length=2, max_length=50)
    age: int | None = Field(None, gt=1, le=100)
    course: str | None = Field(None, max_length=50)
    marks: int | None = Field(None, ge=0, le=100)
    email: EmailStr | None = Field(None, examples=["student@example.com"])
    
    @field_validator("name")
    @classmethod
    def nameChecker(cls, value):
    # Add this check for optional fields 👇
        if value is None:
            return value
        
        if not value.replace(" ", "").isalpha():
            raise ValueError("Name must contain alphabets and spaces only")
    
        return value.title()
    

