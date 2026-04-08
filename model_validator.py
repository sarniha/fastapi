#if age of a patient is greater than 60 then the contact field should have emergency number
from typing import List,Dict,Optional,Annotated
from pydantic import BaseModel,EmailStr,Field,field_validator,model_validator


class Patient(BaseModel):
    name:str
    email:EmailStr
    age:int
    weight:float
    allergies:List[str]
    contact:Dict[str,str]

    @model_validator(mode='after')
    def validate_emergency(cls,model):
        if model.age>60 and 'emergency' not in model.contact:
            raise ValueError('Patients older  than 60 must have an emergency contact')
        else:
            return model

def insert_patient_data(patient:Patient):
    print(patient.age)
    print(patient.name)
    print('inserted')


patient_info={'name':'sanyam','email':'abc@hdfc.com','age':45,'weight':900,'allergies':['pollen','dust'],'contact':{'phone':'289738173','email':'abc@gmail.com'}}   
patient_1=Patient(**patient_info) 
insert_patient_data(patient_1)
    


    