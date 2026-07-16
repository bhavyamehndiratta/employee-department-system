from fastapi import FastAPI
from crud.department import router as department_router
from crud.employee import router as employee_router


app = FastAPI()
app.include_router(department_router)
app.include_router(employee_router)

@app.get("/")
async def home():
    return {"message": "MongoDB Atlas connected successfully!"}
if __name__ == "__main__":
    print("🔥 MAIN.PY block is executing")
    import uvicorn
    print("📦 Loaded routes:", app.routes)
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)

