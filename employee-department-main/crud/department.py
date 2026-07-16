from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from bson import ObjectId
from connection import department_collection

router = APIRouter()

class Department(BaseModel):
    name: str
    description: str

@router.post("/departments")
async def create_department(dept: Department):
    result = await department_collection.insert_one(dept.dict())
    return {"id": str(result.inserted_id), "message": "Department created"}

@router.get("/departments")
async def list_departments():
    departments = []
    async for dept in department_collection.find():
        dept["_id"] = str(dept["_id"])
        departments.append(dept)
    return departments

@router.get("/departments/{dept_id}")
async def get_department(dept_id: str):
    dept = await department_collection.find_one({"_id": ObjectId(dept_id)})
    if not dept:
        raise HTTPException(status_code=404, detail="Department not found")
    dept["_id"] = str(dept["_id"])
    return dept

@router.put("/departments/{dept_id}")
async def update_department(dept_id: str, updated: Department):
    result = await department_collection.update_one(
        {"_id": ObjectId(dept_id)},
        {"$set": updated.dict()}
    )
    if result.modified_count == 0:
        raise HTTPException(status_code=404, detail="Update failed or department not found")
    return {"message": "Department updated"}

@router.delete("/departments/{dept_id}")
async def delete_department(dept_id: str):
    result = await department_collection.delete_one({"_id": ObjectId(dept_id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Department not found")
    return {"message": "Department deleted"}
