from fastapi import FastAPI, HTTPException, Query
import json
app = FastAPI()

def load_data():
    with open("patients.json", "r") as file:
        data = json.load(file)
    return data
@app.get("/")
def home():
    return {"message": "Hello FastAPI"}

@app.get("/about")
def about():
    return {"message": "About FastAPI Application"}

@app.get("/view")
def view():
    data = load_data()
    return data


@app.get("/patient/{patient_id}")
def get_patient(patient_id):
    data = load_data()
    
    
    if patient_id in data:
        return data[patient_id]
    
    raise HTTPException(status_code=404, detail="Patient not found")

@app.get("/sort")
def sort_patients(sort_by: str = Query(..., description="sort on the basis of height,weight and bmi"),order: str= Query("asc", description="order can be asc or desc")):
    
    valid_data = ["height","weight","bmi"]
    
    if sort_by not in valid_data:
        raise HTTPException(status_code=400, detail="Invalid field select from {valid_data}")
    
    if order not in ["asc","desc"]:
        raise HTTPException(status_code=400, detail="Invalid order parameter")
    
    data = load_data()
    
    
    sort_order = True if order == "desc" else False
    sorted_data = sorted(data.values(), key=lambda x: x.get(sort_by, 0), reverse=sort_order)

    return sorted_data
