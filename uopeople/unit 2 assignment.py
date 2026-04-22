
print("DISCOUNT CALCULATOR")

number_of_items = int(input("Enter the number of items you want to order: "))

prices = { "item1": 20, "item2": 25, "item3": 150}


def project(prices):
    if number_of_items == 1:
        first_item = input("Choose your first item from either item1, item2 or item3: ")
        print("You ordered item: ",first_item)
        print("You get no discount")
        def cost():
           if first_item == "item1":
            print(prices["item1"])   
           elif first_item == "item2":
            print(prices["item2"])
           elif first_item == "item3": 
            print(prices["item3"])
           else:
            print("Invalid item")
        print("Total price is: ", cost)
        cost()

    elif number_of_items == 2:
        first_item = input("Choose your first item from item1,item2,item3: ")
        second_item = input("Choose your second item from item1,item2,item3: ")
        print("You ordered two items")
        print("You get 10%/ discount")
        print("Your items are: ",first_item, "and",second_item)

        def after_discount():
            total = prices["item1"] + prices["item2"]
            total = prices["item1"] + prices["item3"]
            total = prices["item2"] + prices["item3"]
            discount = total * 0.10
            final_price = total - discount
            print("Total price after discount is: ",final_price)
        after_discount()

    elif number_of_items == 3:
        print("You have a gift pack, your discount is 25%")
        print("Your items are: item1, item2, item3")
        def after_discount():
            total_price = 195
            discount = total_price * 0.25
            final_price = total_price - discount
            print("Total price after discount is: ",final_price)
        after_discount()

    else:
        print("Invalid number try again")

project(prices)