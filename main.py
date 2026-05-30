list1 = [38420, 52920, 22487, 22983, 60933, 36220]
list2 = ["coding", "is", "fun", "and", "rewarding"]
list3 = list(zip(list1, list2))
print(list3)
list4 = [12223, 12796, 13636, 14844, 16089]
list5 = ["best", "programming", "language", "is", "Python"]
for x,y in zip(list4, list5[::-1]):
    print(x,y)
stock_list = ["Apple", "Google", "Microsoft", "Amazon", "Facebook"]
price_list = [150.25, 2800.50, 300.75, 3500.00, 370.10]
stock_price_dict = {stock_list: price_list for stock_list, price_list in zip(stock_list, price_list)}
print(stock_price_dict)
