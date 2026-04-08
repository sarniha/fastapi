#calculating new field bmi using pre existing fields

from typing import List,Dict,Optional,Annotated
from pydantic import BaseModel,EmailStr,Field,field_validator,model_validator,computed_field


class Patient(BaseModel):
    name:str
    email:EmailStr
    age:int
    weight:float
    height:float
    allergies:List[str]
    contact:Dict[str,str]

    @computed_field
    @property
    def calculate_bmi(self)->float:
        bmi=round(self.weight/(self.height**2),2)
        return bmi


def insert_patient_data(patient:Patient):
    print(patient.age)
    print(patient.name)
    print('BMI',patient.calculate_bmi)
    print('inserted')




patient_info={'name':'sanyam','email':'abc@hdfc.com','age':45,'weight':900,'height':1.54,'allergies':['pollen','dust'],'contact':{'phone':'289738173','email':'abc@gmail.com'}}   
patient_1=Patient(**patient_info) 
insert_patient_data(patient_1)


