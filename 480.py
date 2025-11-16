cities_input = input("Введіть список міст через кому: ")
cities = [city.strip() for city in cities_input.split(',')]
if len(cities) == 1:
    message = cities[0]
elif len(cities) == 2:
    message = f"{cities[0]} and {cities[1]}"
else:
    message = ", ".join(cities[:-1]) + " and " + cities[-1]
print(message)