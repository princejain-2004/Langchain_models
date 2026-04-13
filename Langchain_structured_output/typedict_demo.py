from typing import TypedDict

class Person(TypedDict):

    name: str
    age: int

new_person: Person = {'name': 'Prince Jain', 'age' : 30 }

print(new_person)