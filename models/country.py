from pydantic import BaseModel

class Country(BaseModel):
    country: str
    visa_type: str
    average_salary: str
    cost_of_living: str
    relocation_difficulty: str
    quality_of_life: int
    language: str
    population: str
    climate: str
    description: str 

