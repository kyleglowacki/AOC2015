from aocd import get_data

data = get_data(day=2, year=2015)

#print(data)

lines = data.split()

total = 0
ribs = 0

for line in lines:
    l,w,h = line.split('x')
    l = int(l)
    w = int(w)
    h = int(h)

    
    s1 = l*w
    s2 = w*h
    s3 = h*l

    r1 = w+w+l+l
    r2 = w+w+h+h
    r3 = h+h+l+l

    v = l*w*h
    
    area = 2*(s1+s2+s3)+min(s1,s2,s3)
    total += area
    ribs += (min(r1,r2,r3) + v)
    
print(f"Wrapping Paper = {total}")
print(f"Ribbon = {ribs}")
