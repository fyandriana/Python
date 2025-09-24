# declaration
dictionary = {
    'k1':'v1',
    'k2':'v2',
    'k3':'v3'
}

print(dictionary)

for k,v in dictionary:
    print(k,v)
    # print(k,dictionary[k])

dictionary['k4'] = 'v4'
print(dictionary)

# set
set1 = set('farafy')
print(set1)
set2 = set([1,2,3,4])
print(set2)

#tuple
tuple1 = ('t1','t2')
print(tuple1)
print('type:',type(tuple1))
