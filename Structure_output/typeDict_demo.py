from typing import TypedDict

class person(TypedDict):
    name : str
    age : int

new_person: person = {'name': "ganesh", 'age': '34'}

print(new_person)

