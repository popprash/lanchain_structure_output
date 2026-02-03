from typing import TypedDict

class Person(TypedDict):
    name: str
    age: int

new_person: Person 

new_person= {'name':'nitish', 'age':78}

print(new_person)