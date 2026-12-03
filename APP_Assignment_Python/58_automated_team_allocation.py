from collections import defaultdict
from itertools import combinations
from functools import reduce
from datetime import date
import random, math, sys

STUDENTS = [
    ("Anita",85,"CSE"), ("Rahul",78,"CSE"), ("Priya",92,"CSE"), ("Kiran",80,"CSE"),
    ("Asha",88,"AI"), ("Vijay",76,"AI"), ("Meera",91,"Data Science")
]

def allocate(team_size):
    groups = defaultdict(list)
    for student in STUDENTS: groups[student[2]].append(student)
    for department, members in groups.items():
        possible = list(combinations(members, team_size))
        if not possible: continue
        team = random.choice(possible)
        total = reduce(lambda acc, person: acc+person[1], team, 0)
        return department, team, total, total/len(team)
    raise ValueError("No department has enough students for this team size")

if __name__ == "__main__":
    size = int(sys.argv[1]) if len(sys.argv) > 1 else int(input("Team size: "))
    department, team, total, average = allocate(size)
    print("===== PROJECT TEAM ALLOCATION =====")
    print("Team Size:", size)
    print("Allocation Date:", date.today().strftime("%d-%m-%Y"))
    print("Department:", department)
    for i,(name,marks,_) in enumerate(team,1): print(f"{i}. {name} - {marks}")
    print("Total Marks:", total)
    print(f"Average Marks: {average:.2f}")
