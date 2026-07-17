from fastapi import FastAPI, Path , HTTPException , Query
import json

app = FastAPI()

def load_data():
    with open("patients.json","r") as f:
        data = json.load(f)
    return data


@app.get("/")
def function():
    return {"massege" : "patient management system API"}

@app.get("/about")
def about():
    return {"massege" : "A fully functional API to mange your patient records"}

@app.get("/view")
def view():
    data=load_data()
    return data
## Path parameter: Path parameter is a kind of paramemter which is the dynamic part of thr url by using this we can fetch any particular details .. and works in retrival,update and delete
## you can enhance the redablility of path parameter by using path import 
## the path() function in fastapi is used to provide metadata,validation rules and documentation hints for path parameters in your API endpoints
## Title
## Description
## example
## ge,gt,le,lt
## min_length
## max_length
## regex (these are all constraints)
## Path(...,) three dots means this path parameter is required

@app.get("/patient/{patient_id}")
def view_patient(patient_id: str = Path(..., description= "ID of the patient in the DB" , example="P001")): # so in the /docs you can actually see that we enhanced the readability of the paarameter patient_id by using path parameter
    data=load_data()
    if patient_id in data:
        return data.get(patient_id,0)
    #else:
        #return{"error":"patient not found"}
    raise HTTPException(status_code=404,detail="patient not found")



## Query parameter : is used when in existing endpoints we want to add features like searching filterring .. these parameters are optional

@app.get("/sort")
def sort_patient(sort_by:str=Query(...,description="sort on the basis of height,weight or bmi"),order:str = Query("asc", description="sort in ascending or descending order")):
    valid_fields=["height","weights","bmi"]

    if sort_by not in valid_fields:
        raise HTTPException(status_code=400,detail=f"select from {valid_fields}")



    if order not in ["asc","desc"]:
        raise HTTPException(status_code=400,detail=f"select from asc and desc")

    data = load_data()

    sort_order = True if order == "desc" else False

    sorted_data=sorted(data.values(),key=lambda x: x.get(sort_by,0),reverse=sort_order)
    return sorted_data


@app.get("/filter")
def filterring_Patients(min_bmi : float = Query(0, description="min bmi to filter by",ge=0,le=100)):
    data=load_data()
    # if min_bmi>=100 and min_bmi<=0:
    #     raise HTTPException(status_code=400,detail="enter valid exception")
    
    return [p for p in data.values() if p.get("bmi",0)>=min_bmi ]