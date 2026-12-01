pythonperson = {"name": "Mario", "age": 24}
print(pythonperson["name"])

person = {"first_name": "John", "last_name": "Doe", "age": 30}

person2 = dict(first_name='Sara',last_name='Williams')

print(person2, type(person2))
print(person.get("last_name"))

person['phone'] = '555-555-5555'

print(person)

print(person.keys())

print(person.items())

person3 = person.copy()
person3['city'] = 'Boston'
print(person3)

del(person['age'])
person.pop('phone')
person.clear()


print(len(person2))
print(person)


people = [
    {'name':'Martha','age':30},
    {'name':'Kelvin','age':25}
]

print(people)
print(people[1]['name'])