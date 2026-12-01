from aocd import get_data

data = get_data(day=1, year=2015)

print(data)

lines = data.split()

print(len(lines))

o = lines[0].count('(')
print(f"Open = {o}")
c = lines[0].count(')')
print(f"Close = {c}")

print(f"Floor = {o-c}")

f = 0
s = 0
for i,l in enumerate(lines[0]):
    if l == '(':
        f += 1
    if l == ')':
        f -= 1
    if f < 0 and s == 0:
        print(f"Item at {i+1} caused us to enter the basement")
        s = i+1
print(f"Floor = {f}")
print(f"Seq = {s}")
