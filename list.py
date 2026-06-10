'''
a = [ 1, 2,3,4,5]

print(max(a))
print(a[3])

a.append(10)

print(a)

'''

a = [ 1, 2,3,4,5]
biggest_value = a[0]



for i in a:
     if i > biggest_value:
     
        biggest_value = i
     

print(biggest_value)