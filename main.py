import json
from fastapi import FastAPI, HTTPException, Path, Query
from model import StudentUpdate, Students
from sqlalchemy.orm import Session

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

# # Robust Helper Function with error trapping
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