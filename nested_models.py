from pydantic import BaseModel

class Address(BaseModel):
    city:str
    state:str
    pin:str

class Patient(BaseModel):
    name:str
    gender:str
    age:int
    address:Address


def patient_info(patient:Patient):
    print(patient.address.pin)
    print(patient.age)


address_dict={'city':'patna','state':'bihar','pin':'80001'}
address_1=Address(**address_dict)
patient_dict={'name':'giyan','gender':'M','age':8,'address':address_1}
patient1=Patient(**patient_dict)  
patient_info(patient1)