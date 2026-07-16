from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from bson import ObjectId
from connection import employee_collection

router = APIRouter()

class Employee(BaseModel):
    name: str
    role: str
    department: str  # Can store department name or ID
    email: str

@router.post("/employees")
async def create_employee(emp: Employee):
    result = await employee_collection.insert_one(emp.dict())
    return {"id": str(result.inserted_id), "message": "Employee created"}

@router.get("/employees")
async def list_employees():
    employees = []
    async for emp in employee_collection.find():
        emp["_id"] = str(emp["_id"])
        employees.append(emp)
    return employees

@router.get("/employees/{emp_id}")
async def get_employee(emp_id: str):
    emp = await employee_collection.find_one({"_id": ObjectId(emp_id)})
    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")
    emp["_id"] = str(emp["_id"])
    return emp

@router.put("/employees/{emp_id}")
async def update_employee(emp_id: str, updated: Employee):
    result = await employee_collection.update_one(
        {"_id": ObjectId(emp_id)},
        {"$set": updated.dict()}
    )
    if result.modified_count == 0:
        raise HTTPException(status_code=404, detail="Update failed or employee not found")
    return {"message": "Employee updated"}

@router.delete("/employees/{emp_id}")
async def delete_employee(emp_id: str):
    result = await employee_collection.delete_one({"_id": ObjectId(emp_id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Employee not found")
    return {"message": "Employee deleted"}
