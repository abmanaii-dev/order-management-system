# Order Management System - Version 1.0
# Processes customer orders, manages inventory,
# classifies customers, and generates sales statistics.

# Data structures:
# Inventory: [product_name, stock_quantity, unit_price]
# Order: [customer_name, product_name, quantity]
# Report: [customer_name, product_name, quantity, cost, status]
# Customer: [name, total_spent, accepted_orders, rejected_orders, status]

inventory = [
    ["Tablet", 6, 250],
    ["Headphones", 4, 0],
    ["Camera", 0, 450],
    ["Monitor", 5, 300],
    ["Keyboard", 3, 50],
    ["Speaker", 8, 100]
]

orders = [
    ["Emma", "Headphones", 2],
    ["James", "Monitor", 3],
    ["Oliver", "Camera", 1],
    ["Emma", "Tablet", 4],
    ["Sophia", "Printer", 3],
    ["James", "Headphones", 2],
    ["Oliver", "Speaker", 3],
    ["Emma", "Tablet", 3],
    ["Sophia", "Keyboard", 2],
    ["James", "Monitor", 1],
    ["Oliver", "Headphones", 1],
    ["Sophia", "Keyboard", 1],
    ["Emma", "Tablet", 2],
    ["James", "Monitor", 1],
    ["Oliver", "Speaker", 5],
    ["Sophia", "Camera", 2]
]
remaining = []
price = []
for inven in inventory :
    remaining.append(inven[1])
    price.append(inven[2])
report = []
total_revenue = 0
out_of_stock = []
for order in orders :
    found = False 
    for n in range (len(inventory)):
        
        if inventory[n][0] == order[1] :
            found = True
            
            total = price[n]
            
            if remaining[n] >= order[2] :
                remaining[n] -= order[2]
                total *= order[2]
                total_revenue += total  
                report.append([order[0],order[1],order[2],total,"ACCEPTED"])
            else :
                report.append([order[0],order[1],order[2], 0 , "INSUFFICIENT STOCK"])
            break
    if found == False :
        report.append([order[0], order[1] , order[2] , 0 , "NOT FOUND"])
for n in range(len(remaining)):
    if remaining[n] == 0 :
        out_of_stock.append(inventory[n][0])        
customers = []
accepted_count = 0
rejected_count = 0
for repor in report :
    found = False
    for customer in customers :
        if customer[0] == repor[0]:
            found = True

            if repor[4] == "ACCEPTED" :
                customer[1] += repor[3]
                customer[2] += 1
                accepted_count += 1
                if customer[1] >= 1000:
                    customer[4] = "VIP"
                elif customer[1] < 1000 and customer[1] >= 300 :
                    customer[4] = "REGULAR"
                else:
                    customer[4] = "STANDARD"
            elif repor [4] == "INSUFFICIENT STOCK" or repor[4] == "NOT FOUND":
                customer[3] += 1
                rejected_count += 1
    if found == False :
        if repor[4] == "ACCEPTED" :
            accepted_count += 1
            if repor[3] >= 1000 :
                customers.append([repor[0], repor[3] , 1 , 0 , "VIP"])
            elif repor[3] < 1000 and repor[3] >= 300 :
                customers.append([repor[0] , repor[3] , 1 , 0 , "REGULAR"])
            else :
                customers.append([repor[0], repor[3], 1 , 0 , "STANDARD"])
        elif repor [4] == "INSUFFICIENT STOCK" or repor[4] == "NOT FOUND":
            rejected_count += 1
            customers.append([repor[0] , repor[3] , 0 , 1 , "STANDARD"])
            
print(inventory)
print(remaining)
print(report)
print(customers)
print(out_of_stock)
print(total_revenue)
print(accepted_count)
print(rejected_count)


            
   





            


                    





              


            


