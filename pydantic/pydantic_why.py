# from pydantic import BaseModel,EmailStr, AnyUrl,Field
# from typing import List,Dict,Annotated

# class Patient(BaseModel):
#     age : Annotated[str , Field(gt=0, lt=150 , title="Age of the patient in years" , description="Age must be a positive integer less than 150" , example=["zeeshan" , "ahmed"])]
#     email : EmailStr
#     linkedin_url : AnyUrl
#     name : str
#     weight : float
#     married : bool
#     allergies: List[str]
#     contact_details : dict[str, str]
    
# def update_patient_info(patient: Patient):
#     print(patient.name)
#     print(patient.age)
#     print(patient.weight)
#     print(patient.married)
#     print(patient.allergies)
#     print(patient.contact_details)    
#     print(patient.email)
#     print(patient.linkedin_url)
#     print("inserted successfully")
    
# patient_data = {
#     "age": 30,
#     "name": "John Doe",
#     "weight" : 70.5,
#     "married" : False,
#     "allergies" : ["pollen", "nuts"],
#     "contact_details" : {"phone": "123-456-7890"},
#      "email": "zeeshan@gmail.com",
#     "linkedin_url" : "https://www.linkedin.com",
    
# }

# patient1 = Patient(**patient_data)
# update_patient_info(patient1)


from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):

    name: Annotated[str, Field(max_length=50, title='Name of the patient', description='Give the name of the patient in less than 50 chars', examples=['Nitish', 'Amit'])]
    email: EmailStr
    linkedin_url: AnyUrl
    age: int = Field(gt=0, lt=120)
    weight: Annotated[float, Field(gt=0, strict=True)]
    married: Annotated[bool, Field(default=None, description='Is the patient married or not')]
    allergies: Annotated[Optional[List[str]], Field(default=None, max_length=5)]
    contact_details: Dict[str, str]


def update_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print('updated')

patient_info = {'name':'nitish', 'email':'abc@gmail.com', 'linkedin_url':'http://linkedin.com/1322', 'age': '30', 'weight': 75.2,'contact_details':{'phone':'2353462'}}

patient1 = Patient(**patient_info)

update_patient_data(patient1)