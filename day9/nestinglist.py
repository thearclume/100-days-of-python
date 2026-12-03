capitals = {"France": "Paris",
             "Germany": "Berlin"}


#nested list
travel_log = [
    {"country": "France", "cities_visited": ["Paris", "Lille", "Dijon"], "total_visits": 12},
    {"country": "Germany", "cities_visited": ["Berlin", "Hamburg", "Stuttgart"], "total_visits": 5}
]

#print lille
print(travel_log[0]["cities_visited"][1])

nested_list = ["A", "B", ["C" , "D"]]
# print(nested_list[2][1])

travel_log = {
    "France": {"cities_visited": ["Paris", "Lille", "Dijon"], "total_visits": 12},
    "Germany": {"cities_visited": ["Berlin", "Hamburg", "Stuttgart"], "total_visits": 5}
}

print(travel_log["France"]["cities_visited"][1])