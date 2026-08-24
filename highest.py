marks = {
    "Python": 85,
    "DBMS": 78,
    "Maths": 90
}

highest = 0

for mark in marks.values():
    if mark > highest:
        highest = mark

print(highest)
