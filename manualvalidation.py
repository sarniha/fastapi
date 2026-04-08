from pydantic import BaseModel,EmailStr
from typing import List,Dict,Optional,Field,Annotated
   
class Patient(BaseModel):
    name:Annotated[str,Field(max_length=50,title='name of patient',description='name of patient in less than 50 characters')]
    email:EmailStr
    age:int=Field(gt=0,lt=120)
    weight:Annotated[float,Field(gt=0,strict=True)]
    married:Annotated[bool,Field(default=None)]
    allergies:Optional[List[str]]=None
    contact:Dict[str,str]
       






def insert_patient_data(patient:Patient):
    print(patient.age)
    print(patient.name)
    print('inserted')

def update_patient_data(patient:Patient):
    print(patient.age)
    print(patient.name)
    print('updated')


patient_info={'name':'sanyam','email':'abc@gmail.com','age':90,'weight':900,'married':False,'allergies':['pollen','dust'],'contact':{'phone':'289738173','email':'abc@gmail.com'}}   
patient_1=Patient(**patient_info) 
insert_patient_data(patient_1)
    
