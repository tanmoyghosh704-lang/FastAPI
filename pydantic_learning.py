#Pydantic make sure you do not have to deal with any issue with type casting and data validation other wise you have to write so my codes . for example:

def insert_patient_data(name:str,age:int):
    if type(name) == str and type(age) == int:
        if age<0:
            raise ValueError("age can not be negetive")
        else:
            print(age)
            print(name)
            print("inserted into database")
    raise TypeError("incorrect datatypes")

#step:1
# for pydantic we build a pydantic class and defined the ideal schema for the class

#step:2
# pydantic will automatically validate your data and coerce it into the correct python types
# if the data doesnot meet the model's requirements, pydantic raise a validation Error

#step:3 
# THis ensures that every part of your program works with clean,type-safe and logically valid data

from pydantic import BaseModel,EmailStr,AnyUrl,Field
from typing import List,Dict,Optional,Annotated

class patient(BaseModel):

    name: Annotated[str,Field(max_length=50,title="Name of the patient",description="Give patient name within 50 char",examples=["Nitish",'Tanmoy'])] #str=Field(max_length=50)
    email: EmailStr
    LinkedIN_url: AnyUrl
    age: int =Field(gt=0,lt=120)
    weight: Annotated[float,Field(gt=0,strict=True)] #Field is using for value validation and this strict function will not let the value type type casting that is normally "75.2" is  string but pydantic take it as float to avoid error if you set your typecaste a float earlier but strict function will not let you do that
    married: Annotated[bool, Field(default=None,description="Is the patient married or not",)] # defauls value becomes False 
    allergies: Annotated[Optional[List[str]],Field(default=None,max_length=5)]
    contact_details: Optional [Dict[str,str]] = None

#Field function is used for attaching metadata also so that other developer can understand your code easily.

patient_info={"name": "Nitish" ,"LinkedIN_url" : "https://linked.com/1322" , "email": "abc@gmail.com","age": 30, "weight" : 56.6,  "allergies" : ["pollen","dust"," brinjal "], "contact_details": {"mob_no":"1111111111"}}

def insert_patient_data(patient:patient):
    
            print(patient.age)
            print(patient.email) #without @ this code will not work 
            print(patient.name)
            print(patient.weight)
            print(patient.married)

            print("inserted into database")

patient1=patient(**patient_info)

insert_patient_data(patient1)

def update_patient_data(patient:patient):
    
            print(patient.age)
            print(patient.name)
            print(patient.weight)
            print("updated into database")

patient2=patient(**patient_info)

update_patient_data(patient2)



from pydantic import field_validator
# Field validator

class patient1(BaseModel):
    name: str
    email: EmailStr
    age: int
    weight: float
    married: Optional[bool]=None
    allergies: List[str]
    Contact_details:Optional[Dict[str,str]]=None

    @field_validator("email")
    @classmethod
    def email_validator(cls,value):
        valid_domains=["hdfc.com","icici.com"]
        #abc@gnail.com
        domain_name=value.split("@")[-1]
        if domain_name not in valid_domains:
              raise ValueError("Not a valid domain")
        return domain_name
        
    @field_validator("name")
    @classmethod
    def name_transformation(cls,value):
          return value.upper()
        
patient_info={"name": "tuban" , "email": "abc@hdfc.com","age": 30, "weight" : 56.6,  "allergies" : ["pollen","dust"," brinjal "], "contact_details": {"mob_no":"1111111111"}}

def update_patient_data(patient:patient1):
    
            print(patient.age)
            print(patient.name)
            print(patient.weight)
            print("updated into database")

patient3=patient1(**patient_info) 
update_patient_data(patient3)

# now if the age of the patient is more than 60 then in their contact details we need a emergency ph number must otherwise we will not let him create the profile


# model validator


from pydantic import field_validator, model_validator
# Field validator

class patient2(BaseModel):
    name: str
    email: EmailStr
    age: int
    weight: float
    married: Optional[bool]=None
    allergies: List[str]
    Contact_details:Optional[Dict[str,str]]=None
    
    @model_validator(mode="before")
    def validate_emergency_contact(cls,model):
          if model["age"] >60 and "emergency" not in model["contact_details"]:
                raise ValueError("patients older than 60 must have emergency contact")
          return model


patient_info={"name": "tuban" , "email": "abc@hdfc.com", "age": 65, "weight" : 56.6,  "allergies" : ["pollen","dust"," brinjal "], "contact_details": {"emergency":"1111111111"}}

def insert_patient_data(patient:patient2):
    
            print(patient.age)
            print(patient.email) #without @ this code will not work 
            print(patient.name)
            print(patient.weight)
            print(patient.married)

            print("inserted into database")

patient4=patient2(**patient_info) 
update_patient_data(patient4)



# computed field 

from pydantic import computed_field
# Field validator

class patient3(BaseModel):
    name: str
    email: EmailStr
    age: int
    weight: float #kg
    height: float #mtrs
    married: Optional[bool]=None
    allergies: List[str]
    Contact_details:Optional[Dict[str,str]]=None

    @computed_field
    @property
    def calculate_bmi(self) -> float:
        bmi = round(self.weight/(self.height**2),2)
        return bmi
           
    

patient_info={"name": "tuban" , "email": "abc@hdfc.com", "age": 65, "weight" : 56.6, "height" : 1.65 , "allergies" : ["pollen","dust"," brinjal "], "contact_details": {"emergency":"1111111111"}}

def insert_patient_data(patient:patient3):
    
            print(patient.age)
            print(patient.email) #without @ this code will not work 
            print(patient.name)
            print(patient.weight)
            print("BMI" , patient.calculate_bmi)
            print(patient.married)

            print("inserted into database")

patient5=patient3(**patient_info) 
insert_patient_data(patient5)


# Nested Models

from pydantic import BaseModel

class Address(BaseModel):
    city : str
    state : str
    pin : str

class patient4(BaseModel):
    name: str
    gender: str
    age: int
    address: Address

address_dict={"city":"kolkata","state": "kolkata","pin":"700151"}
address1=Address(**address_dict)
patient_dict={"name":"tanmoy","gender":"male","age":55,"address":address1}

patient6=patient4(**patient_dict)
print(patient6)
print(patient6.address.city)


temp=patient6.model_dump()  # make dictionary

print(temp)

temp1=patient6.model_dump_json()
print(temp1)

temp2=patient6.model_dump(include=["name","gender"]) 
print(temp2)
temp3=patient6.model_dump(exclude={"address":["state"]}) 
print(temp3)

