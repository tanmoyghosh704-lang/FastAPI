from fastapi import FastAPI,HTTPException,Path
from fastapi.responses import JSONResponse

from pydantic import BaseModel,computed_field,Field
from typing import Annotated,Optional,Literal
import json

app=FastAPI()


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

class patient_update(BaseModel):
    
    name : Annotated[Optional[str],Field(default=None)]
    city : Annotated[Optional[str],Field(default=None)]
    age : Annotated[Optional[int],Field(default=None,gt=0)]
    gender : Annotated[Optional[Literal["male","female","others"]],Field(default=None)]
    height : Annotated[Optional[float],Field(default=None,gt=0)]
    weight : Annotated[Optional[float],Field(default=None,gt=0)]

def load_data():
    with open("patients.json","r") as f:
        data=json.load(f)
    return data

def save_data(data):
    with open("patients.json","w") as f:
        json.dump(data,f)

@app.put("/edit/{patient_id}")
def update_patient(patient_update : patient_update,patient_id:str=Path(...,description="give your patient id")):
    data=load_data()
    if patient_id not in data:
        raise HTTPException(status_code=404,detail="patient is not in the database")
    existing_patient_info=data[patient_id]
    updated_patient_info=patient_update.model_dump(exclude_unset=True) # without exclude unset the rest of the none values also #come into the dict before converting the pydantic object into dict
    for key,value in updated_patient_info.items():
        existing_patient_info[key]=value

    

    # but we need a logic using which when weight changes based on that bmi and verdict also change

    # existing_patient_info -> pydantic object -> updated bmi + verdict -> convert to dict

    # existing_patient_info -> pydantic object
    existing_patient_info["id"]=patient_id  #since id was not there in existing_Patient_id 
    patient_pydantic_obj = Patient(**existing_patient_info) 

    existing_patient_info=patient_pydantic_obj.model_dump(exclude=["id"])

    #add this dict 
    data[patient_id]=existing_patient_info

    save_data(data)

    return JSONResponse(status_code=200,content={"message":"patient updated"})


@app.delete("/delete/{patient_id}")
def delete_patient(patient_id:str):
    data=load_data()
    if patient_id not in data:
        raise HTTPException(status_code=404,detail="patient is not in the database")
    
    del data[patient_id]
    save_data(data)
    return JSONResponse(status_code=200,content={"message":"patient deleted"})
