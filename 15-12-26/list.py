cities = ["Chennai", "Pune", "Madurai"]
cities.append("Delhi")
cities.insert(0, "Mumbai")
cities.remove("Pune")
cities.sort()
print(cities)
print(cities[0], cities[-1], cities[1:3],len(cities))
last = cities.pop()
print(last, cities)

squares = [n * n for n in range(10) if n % 2 == 0]
print (squares)
