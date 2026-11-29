record = {"title": "Python", "hours": 10}
record["hours"] = 15
record["completed"] = False
pair = (record["title"], record["hours"])
name, count = pair
print(record)
print(pair)
print(name, count)