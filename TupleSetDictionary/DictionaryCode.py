info = {'name' : 'Sujan', 'age' : 22, 'eligible' : True}
print(info)
print(info['name'])
print(info.get('eligible'))

info['DOB'] = 2003
print(info)

info.update({'age' : 20})
print(info)

info.pop('age')
print(info)