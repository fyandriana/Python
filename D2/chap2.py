import random

wait_time = random.randint(1,60)
# print(wait_time)

#
vowels = ['a','e','i','o','u','y']
# word = input('enter a word:')
# for ch in word:
#     if ch in vowels:
#         print(ch," is a vowel")
#     else:
#         print(ch,'is a consonant')

list = [1,2,3,4]
copied_list = list

print('list: ',list)
print('copied list:',copied_list)

copied_list.append(5)
print('after append 5')
print('list: ',list)
print('copied list:',copied_list)

list.remove(4)
print('after remove 4')
print('list: ',list)
print('copied list:',copied_list)

print('list len:', len(list))
print(list[-4])

print('asw'*3)

