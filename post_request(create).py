from fastapi import FastAPI, Path, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel,Field,computed_field
from typing import Annotated,Literal
import json

app=FastAPI()

def load_data():
    with open("patients.json","r") as f:
        data=json.load(f)
    return data

def save_data(data):
    with open("patients.json","w") as f:
        json.dump(data,f)

class Patient(BaseModel):

    id : Annotated[str, Field(...,description="ID of the patient",example="P001")]
    name : Annotated[str,Field(...,description="Nmae of the patient")]
    city : Annotated[str,Field(...,description="city where the patient is living")]
    age : Annotated[int,Field(...,gt=0,lt=120,description="Age of the patient")]
    gender : Annotated[Literal["male","female","others"],Field(...,description="Gemder of the patient")]
    height : Annotated[float,Field(...,gt=0,description="Height of the patient of meters")]
    weight : Annotated[float,Field(...,gt=0,description="weight of the patient in kgs")]

    @computed_field
    @property
    def bmi(self)->float:
        bmi=round(self.weight/(self.height**2),2)
        return bmi
    
    @computed_field
    @property
    def verdict(self)->str:
        if self.bmi < 18.5:
            return "under_weight"
        elif self.bmi< 25:
            return "normal"
        elif self.bmi< 30:
            return "normal"
        return "obese"
    

@app.post("/create")
def create_patient(patient: Patient):
    #load existing data
    data=load_data()
    #check if the patient already exists
    if patient.id in data:
        raise HTTPException(status_code=400,detail="Patient already exists")
    #new patient add to the database
    data[patient.id]=patient.model_dump(exclude=["id"]) #model_dump convert the pydantic object into json format 

    #save  into json file
    save_data(data)

    return JSONResponse(status_code=201,content={"messege":"patient created sucessfully"})