info = {"Carla", 19, False, 5.9, 19}
print(info)
for item in info:
    print(item)

info.add("Sujan")
print(info)
info.remove(5.9)
print(info)

if "Carla" in info:
    print("Carla is present")
else:
    print("Carla is absent")


cities = {"Tokyo", "Madrid", "Berlin", "Delhi"}
cities2 = {"Tokyo", "Seoul", "Kabul", "Madrid"}
cities3 = cities.union(cities2)
print(cities3)

