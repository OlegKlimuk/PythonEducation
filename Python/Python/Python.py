# print('x y z w')
# for x in range(2):
#     for y in range(2):
#         for z in range(2):
#             for w in range(2):
#                 if not((not(y<=x)) or (z <= w) or not z):
#                     print(x,y,z,w)


# a = []
# al = set()
# while True:
#     x = input()
#     if x == "":
#         break
#     else:
#         a.append(x)
#         al.update(set(x))
# al = sorted(al)
# res = [["0"] * len(al) for _ in range(len(al))]
# for i in range(len(res)):
#     for j in range(len(res[i])):
#         if al[i] + al[j] in a:
#             res[i][j] = "1"
# print(f'  {" ".join(al)}')
# for i in range(len(res)):
#     print(f'{al[i]} {" ".join(res[i])}')

# from pickle import TRUE


# def process_number(N):
#     # Шаг 1: Двоичная запись без '0b'
#     bin_str = bin(N)[2:]
    
#     # Шаг 2: Определяем четность суммы цифр
#     digit_sum = sum(int(d) for d in bin_str)
    
#     if digit_sum % 2 == 0:  # Четная сумма
#         # Дописываем 0 справа
#         new_bin = bin_str + '0'
#         # Заменяем два левых разряда на '10'
#         if len(new_bin) >= 2:
#             new_bin = '10' + new_bin[2:]
#         else:
#             new_bin = '10'  # Если длина меньше 2
#     else:  # Нечетная сумма
#         # Дописываем 1 справа
#         new_bin = bin_str + '1'
#         # Заменяем два левых разряда на '11'
#         if len(new_bin) >= 2:
#             new_bin = '11' + new_bin[2:]
#         else:
#             new_bin = '11'  # Если длина меньше 2
    
#     # Преобразуем обратно в десятичное число
#     R = int(new_bin, 2)
#     return R

# # Ищем минимальное N, для которого R > 40
# min_N = None
# for N in range(1, 100):  # Проверяем числа от 1 до 100
#     R = process_number(N)
#     if R > 40:
#         min_N = N
#         break

# print(f"Минимальное N: {min_N}, R = {process_number(min_N)}")



# n = 1
# while True:
#     t = bin(n)[2:]
#     if t.count('1') % 2 == 0:



# # Матрица расстояний из таблицы
# roads = [
#     [0, 39, 39, 39, 39, 0, 0],   # 1
#     [39, 0, 0, 0, 0, 53, 30],    # 2
#     [39, 0, 0, 21, 0, 31, 0],    # 3
#     [39, 0, 21, 0, 21, 0, 0],    # 4
#     [39, 0, 0, 21, 0, 0, 13],    # 5
#     [0, 53, 31, 0, 0, 0, 30],    # 6
#     [0, 30, 0, 0, 13, 30, 0],    # 7
# ]

# # Соответствие номеров и букв
# # 1 — D, 2 — B, 3 — C, 4 — G, 5 — E, 6 — F, 7 — A

# # D -> B: 1 -> 2
# # F -> A: 6 -> 7

# distance_DB = roads[0][1]  # 39
# distance_FA = roads[5][6]  # 30

# result = distance_DB + distance_FA
# print(result)  # 69
'''
#5
n = 1
while True:
    t = bin(n)[2:]
    if t.count('1') % 2 == 0:
        t = '10' + t[2:] + '0'
    else:
        t = '11' + t[2:] + '1'
    r = int(t, 2)
    if r > 40:
        print(n)
        break
    n += 1
'''
# word = 'Hello world'
# for i in word:
#     print(i)


# #программа будет осуществлять поиск определённого символа в строке
# word = 'Hello world'
# for i in word:
#     if i == 'l':
#         print('Yes')



# count = 0
# word = 'Hello world'
# for i in word:
#     if i == 'l':
#         count += 1
# print('Count:', count)


# i = 5
# while i < 15:
#     print(i)
#     i += 2


# i = True
# while i:
#     if input('EnterDate: ') == 'Stop':
#          i = False
# print('')

# for i in range(1, 11):
#     if i == 5:
#         print(i)
#         break


# for i in range(1, 11):
#     if i == 5:
#         break
#     if i % 2 == 0:
#         continue
#     print(i)



# #программа для нахождения символов в определённой строке
# found = None
# for i in 'Hello':
#     if i == 'r':
#         found = True
#         break
#     else:
#         found = False
#         print(found)



'''
#5
for n in range(1, 100):
    s = bin(n)[2:]
    if s.count('1') % 2 == 0:
        s = '10' + s[2:] + '0'
    else:
        s = '11' + s[2:] + '1'
    r = int(s, 2)
    if r > 40:
        print(n)
        break
'''

'''
#5
n = 1
while True:
    t = bin(n)[2:]
    if t.count('1') % 2 == 0:
        t = '10' + t[2:] + '0'
    else:
        t = '11' + t[2:] + '1'
    r = int(t, 2)
    if r > 40:
        print(n)
        break
    n += 1
'''

#nums = [5,7,8,9,3]
#print(nums)

# nums = [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]

# nums [0] = 500
# nums [5] = 3.02
# print (nums)

'''
numbers = [5,2,7]

numbers[2] = 100
numbers.append(100)

numbers.append(True)

print(numbers)


numbers = [5,2,7]
numbers[2] = 100
numbers.append(100)
numbers.insert(1,True)
numbers.extend([5,6,8])
numbers.reverse()
numbers.sort()
print(numbers)
'''

'''
nums = [5,2,7, "50", False]
for el in nums:
	print(el)
'''

'''
n = int(input("Enter length: "))
user_list = []
i = 0
while i<n:
    user_list.append(input("Enter element #" + str(i) + ":"))
    i +=1
print(user_list)
'''


# Перебираем трёх возможных победителей
for winner in ['S', 'H', 'A']:
    S = (winner == 'S')
    H = (winner == 'H')
    A = (winner == 'A')
    
    # Прогноз Ника верен, если он сказал "Шумахер" и Шумахер победил
    N = S
    
    # Утверждение Джонса: H -> (S and not N)
    # Если H ложно, то импликация истинна автоматически
    # Если H истинно, то проверяем (S and not N)
    Jones_statement = (not H) or (S and (not N))
    
    # Третий друг: Алези не победил
    Third_statement = not A
    
    if Jones_statement and Third_statement:
        print(f"Победил: {'Шумахер' if S else 'Хилл' if H else 'Алези'}")
        break
