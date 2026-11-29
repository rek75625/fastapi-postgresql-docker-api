import json
from fastapi import FastAPI, HTTPException, Path, Body, Depends, Query
from db import StudentDB, get_db
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from model import StudentCreate, StudentUpDate, StudentsResponse

app = FastAPI()


# Cors Midddeleware
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware, 
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# To get a one student by ID, we can use the following endpoint:
@app.get("/students/{std_id}",response_model=StudentsResponse)
def get_student_by_id(std_id: str = Path(..., description="ID of the student to retrieve"), db: Session = Depends(get_db)):
    student = db.query(StudentDB).filter(StudentDB.id == std_id).first()
    if not student:
        raise HTTPException(status_code=404, detail=f"Student with id: {std_id} not found")
    return student

@app.post("/createStudent", status_code=201, response_model=StudentsResponse)
def create_student(student: StudentCreate, db: Session = Depends(get_db)):
    existing_student = db.query(StudentDB).filter(StudentDB.id == student.id).first()
    if existing_student:
        raise HTTPException(status_code=400, detail=f"Student with id: {student.id} already exists")
    
    new_student = StudentDB(**student.model_dump(exclude={"grade"}))
    db.add(new_student)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"This email: {student.email} already exists or has been used by another student")
    db.refresh(new_student)
    return new_student


#
@app.put("/updateStudent/{std_id}", response_model=StudentsResponse)
def update_student(
    std_id: str = Path(..., description="ID of the student to update"), 
    # Remove = None so FastAPI enforces a mandatory request body
    student_update: StudentUpDate = Body(...), 
    db: Session = Depends(get_db)
):
    student = db.query(StudentDB).filter(StudentDB.id == std_id).first()
    if not student:
        raise HTTPException(status_code=404, detail=f"Student with id: {std_id} not found")
    
    # Safely convert to dictionary 
    update_data = student_update.model_dump(exclude_unset=True)
    
    for attr, value in update_data.items():
        setattr(student, attr, value)
        
    try:
        db.commit()
    except IntegrityError as e:
        db.rollback()
        # Generic message safely covers all unique constraint or foreign key violations
        raise HTTPException(
            status_code=400, 
            detail="Update failed. A unique constraint was violated (e.g., duplicate email or identifier)."
        )
        
    db.refresh(student)
    return student


# Delete student by ID
@app.delete("/deleteStudent/{std_id}")
def delete_student(std_id: str = Path(..., description="ID of the student to delete"), db: Session = Depends(get_db)):
    student = db.query(StudentDB).filter(StudentDB.id == std_id).first()
    if not student:
        raise HTTPException(status_code=404, detail=f"Student with id: {std_id} not found")
    db.delete(student)
    db.commit()
    return {"detail": f"Student with id: {std_id} deleted successfully"}


# SORTED_FILTERATIONS = ["name", "age", "marks"]
# # Standardized to "desc" to match common query patterns
# SORTED_ORDERS = ["asc", "desc"]

@app.get("/students")
def filterStudents(
    course: str | None = Query(None, description="Show enrolled students only",openapi_examples={"default": {"summary": "Example Course Name", "value": "Python"}}), 
    sortedBy: str | None = Query(None, description="Field to sort students by", openapi_examples={"default": {"summary": "Example sorted by marks, age, or name", "value": "marks"}}), 
    orderBy: str | None = Query("asc", description="Order direction: asc or desc", openapi_examples={"default": {"summary": "Example ordered by asc or desc", "value": "desc"}}), 
    page: int = Query(1, ge=1, description="Paginations of records", openapi_examples={"default": {"summary": "Paginations in num of records", "value": "1"}}), 
    limit: int = Query(2, ge=1,le=100, description="Number of records to retrieve", openapi_examples={"default": {"summary": "Number of records to retrieve", "value": "10"}}), 
    db: Session = Depends(get_db)
):
    query = db.query(StudentDB)
    
    if course:
        query = query.filter(StudentDB.course.ilike(f"%{course}%"))
    
    if sortedBy:
        if not hasattr(StudentDB, sortedBy):
            raise HTTPException(status_code=400, detail=f"Invalid sorting field '{sortedBy}'")
        order_column = getattr(StudentDB, sortedBy)
        if orderBy == "desc":
            order_column = order_column.desc()
        else:
            order_column = order_column.asc()
        query = query.order_by(order_column)
    
    total_students = query.count()
    students = query.offset((page - 1) * limit).limit(limit).all()
    
    return {
        "page": page,
        "limit": limit,
        "total_students": total_students,
        "students": students
    }

# def loadData():
#     try:
#         with open("students.json", "r") as file:
#             return json.load(file)
#     except FileNotFoundError:
#         # Prevents a complete crash if the file is missing
#         return {} 
#     except json.JSONDecodeError:
#         return {}

# def saveData(data):
#     try:
#         with open("students.json", "w") as file:
#             json.dump(data, file, indent=4)
#     except Exception as e:
#         print(f"Error occurred while saving data: {e}")


# @app.get('/students')
# def students():
#     return loadData()

# @app.get('/students/{std_id}')
# def getStudentById(
#     std_id: str = Path(
#         ...,
#         description="Required parameter",
#         openapi_examples={
#             "default": {
#                 "summary": "Example Student ID",
#                 "value": "S001"
#             }
#         }
#     )
# ):
#     data = loadData()
#     if std_id not in data:
#         raise HTTPException(status_code=404, detail=f"Student with this id: {std_id} not found")
#     return data[std_id]

# @app.get('/filter')
# def toFilterStudent(
#     course: str = Query(
#         None,
#         description="Show enrolled students only",
#         openapi_examples={
#             "default": {
#                 "summary": "Example Course Name",
#                 "value": "Python"
#             }
#         }
#     )
# ):
#     data = loadData()
#     if course is None:
#         return data
    
#     filteredDict = {}
#     for std_id, info in data.items():
#         # Safely handle missing 'course' keys inside students.json entries
#         student_course = info.get("course")
#         if student_course and student_course.lower() == course.lower():
#             filteredDict[std_id] = info
            
#     return filteredDict


# SORTED_FILTERATIONS = ["name", "age", "marks"]
# # Standardized to "desc" to match common query patterns
# SORTED_ORDERS = ["asc", "desc"]

# @app.get("/sort")
# def sortStudents(
#     sortedBy: str = Query(
#         "marks",  # Provide a default fallback value instead of None
#         description="Field to sort students by",
#         openapi_examples={
#             "default": {
#                 "summary": "Example sorted by marks, age, or name",
#                 "value": "marks"
#             }
#         }
#     ),
#     orderBy: str = Query(
#         "asc",  # Provide a default fallback value instead of None
#         description="Order direction: asc or desc",
#         openapi_examples={
#             "default": {
#                 "summary": "Example ordered by asc or desc",
#                 "value": "desc"
#             }
#         }
#     )
# ):
#     data = loadData()
    
#     # 1. Validate inputs (Ensure inputs are strictly within permitted options)
#     if sortedBy not in SORTED_FILTERATIONS:
#         # Added the missing 'f' for proper string interpolation
#         raise HTTPException(status_code=400, detail=f"Invalid sorting field '{sortedBy}'. Choose from {SORTED_FILTERATIONS}") 
        
#     if orderBy not in SORTED_ORDERS:
#         raise HTTPException(status_code=400, detail=f"Invalid sorting order '{orderBy}'. Choose from {SORTED_ORDERS}") 
    
#     # 2. Reformat the dictionary dataset into a sortable flat list
#     studentsList = []
#     for sid, info in data.items():
#         # Using .copy() avoids permanently mutating your original loaded dataset references
#         student_copy = info.copy()
#         student_copy['id'] = sid
#         studentsList.append(student_copy)
    
#     # 3. Apply sorting logic cleanly
#     is_reverse = (orderBy == "desc")
    
#     # Lambda safely reads the chosen property, tracking asc vs desc perfectly
#     sortedStudentList = sorted(studentsList, key=lambda s: s.get(sortedBy), reverse=is_reverse)
    
#     return sortedStudentList


# # paginations
# @app.get("/pagination")
# def paginations(page:int=Query(
#         1, ge=1, # Provide a default fallback value instead of None
#         description="Paginations of records",
#         openapi_examples={
#             "default": {
#                 "summary": "Paginations in num of records",
#                 "value": "1"
#             }
#         }
#     ),limit:int=Query(
#         2,ge=1,le=100,  # Provide a default fallback value instead of None
#         description="Limitation per page",
#         openapi_examples={
#             "default": {
#                 "summary": "Limitation in num per page",
#                 "value": "2"
#             }
#         }
#     )):
#     data = loadData()
#     # conversion dictionary to list
#     studentsList = []
#     for sid, info in data.items():
#         # Using .copy() avoids permanently mutating your original loaded dataset references
#         student_copy = info.copy()
#         student_copy['id'] = sid
#         studentsList.append(student_copy)
    
#     startValue = (page-1) * limit
#     endValue = startValue + limit
#     studentsPerPage = studentsList[startValue:endValue]
#     totalStudents = len(studentsList)
#     return {
#         "page":page,
#         "limit":limit,
#         "total_students":totalStudents,
#         "students_per_page":studentsPerPage,
#     }
    
    

# @app.post("/create", status_code=201)
# def createStudent(student:Students):
#     data = loadData()
#     if student.id in data:
#         raise HTTPException(status_code=400, detail=f"Student with this id: {student.id} already exists")
#     data[student.id] = student.model_dump(exclude={"id","grade"})  # Use model_dump() to convert Pydantic model to dict
#     saveData(data)
#     return {"message": "Student created successfully", "student": student.model_dump()}

# # Update student by ID
# @app.put("/update/{std_id}")
# def updateStudent(studentUpdate: StudentUpdate, std_id: str = Path(...,description="ID of the student to update")):
#     data = loadData()
#     if std_id not in data:
#         raise HTTPException(status_code=404, detail=f"Student with id: {std_id} not found")
    
#     # Update the student information
#     for attr, value in studentUpdate.model_dump(exclude_unset=True).items():
#         if value is not None:
#             data[std_id][attr] = value

#     saveData(data)
#     return {"message": "Student updated successfully", "student": data[std_id]}

# # Delete student by ID
# @app.delete("/delete/{std_id}")
# def deleteStudent(std_id: str = Path(...,description="ID of the student to delete")):
#     data = loadData()
#     if std_id not in data:
#         raise HTTPException(status_code=404, detail=f"Student with id: {std_id} not found")
    
#     del data[std_id]
#     saveData(data)
#     return {"message": "Student deleted successfully"}