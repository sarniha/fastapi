from typing import List,Dict,Optional,Annotated
from pydantic import BaseModel,EmailStr,Field,field_validator


class Patient(BaseModel):
    name:str
    email:EmailStr
    age:int
    weight:float
    allergies:List[str]
    contact:Dict[str,str]

    @field_validator('email')
    @classmethod
    def email_validator(cls,value):
        valid_domains=['hdfc.com','icici.com']
        domain_name=value.split('@')[-1] 
        if domain_name not in valid_domains:
            raise ValueError('not a valid domain')
        return value
    
    @field_validator('name')
    @classmethod
    def transform_name(cls,value):
        return value.upper()



def insert_patient_data(patient:Patient):
    print(patient.age)
    print(patient.name)
    print('inserted')

def update_patient_data(patient:Patient):
    print(patient.age)
    print(patient.name)
    print('updated')

patient_info={'name':'sanyam','email':'abc@hdfc.com','age':90,'weight':900,'allergies':['pollen','dust'],'contact':{'phone':'289738173','email':'abc@gmail.com'}}   
patient_1=Patient(**patient_info) 
insert_patient_data(patient_1)
    


