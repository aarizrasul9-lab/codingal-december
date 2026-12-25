s1 = {2, 3, 1}
s2 = {'b', 'a', 'c'}
print(list(zip(s1, s2)))



list1 = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120]
list2 = [100, 200, 300, 400, 500, 600, 700, 800, 900, 1000, 1100, 1200]

for x, y in zip(list1, list2[::-1]):
    print(x, y)




stocks = ['reliance', 'infosys', 'tcs']
prices = [2175, 1127, 2750]

print(dict(zip(stocks, prices)))