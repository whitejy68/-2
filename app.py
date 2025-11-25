#과제 32
set1 = {3, 7, 12, 18, 25}
set2 = {12, 18, 30, 35, 40}

print("합집합:", set1.union(set2))         
print("교집합:", set1.intersection(set2))

#과제 33
set1 = {3, 7, 12, 18, 25}
set2 = {12, 18, 30, 35, 40}

print("차집합 (set1 - set2):", set1.difference(set2))  
print("대칭차집합:", set1.symmetric_difference(set2))

#과제 34
my_set = {5, 10, 15, 20, 25}
my_set.update({100})
print("업데이트된 집합:", my_set)

#과제 35
a = {100, 200, 300, 400, 500}
b = {400, 500, 600, 700, 800}

a1 = a.copy()
a1.intersection_update(b)
print("intersection_update 결과:", a1)

a2 = a.copy()
a2.difference_update(b)
print("difference_update 결과:", a2)

a3 = a.copy()
a3.symmetric_difference_update(b)
print("symmetric_difference_update 결과:", a3)

#과제 36
a = {100, 200, 300, 400, 500}
b = {100, 200, 300, 400, 500}

if a.issuperset(b) and a.issubset(b):
    print("동시")
elif a.issuperset(b):
    print("상위")
elif a.issubset(b):
    print("부분")

#과제 37
my_set = {3, 6, 9, 12, 15} 
my_set.add(1000)
my_set.pop()
print("최종 집합:", my_set)

#과제 38
multiples = {x for x in range(1, 101) if x % 3 == 0 and x % 5 == 0}
print(multiples)