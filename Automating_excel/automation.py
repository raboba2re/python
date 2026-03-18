import openpyxl
inv_file = openpyxl.load_workbook("inventory.xlsx")
product_list = inv_file["Sheet1"]
product_per_supplier = {}
total_value_per_supplier ={}
items_less_than_10 ={}
#calculate of number of product per supplier
for product_row in range(2, product_list.max_row +1):
    supplier_name = product_list.cell(product_row, 4).value
    Num_items= product_list.cell(product_row, 2).value
    price_of_items = product_list.cell(product_row, 3).value
    product_number = product_list.cell(product_row, 1).value
    inventory_price = product_list.cell(product_row, 5)
    
    if supplier_name in product_per_supplier:
        current_num_product = product_per_supplier.get(supplier_name)
        product_per_supplier[supplier_name]= current_num_product+1
    else:
        #print(f"Adding a new Supplier, Supplier's name: {supplier_name}")
        product_per_supplier[supplier_name] = 1 
        #print(product_per_supplier)
    
#caculation for number of invetory per supplier 
    if supplier_name in total_value_per_supplier:
        current_total_value =  total_value_per_supplier.get(supplier_name)
        total_value_per_supplier[supplier_name]= current_total_value + Num_items * price_of_items
    else:
        total_value_per_supplier[supplier_name] = Num_items * price_of_items
#print(product_per_supplier)
#print(total_value_per_supplier)

#calculation for items less than 10 in stuck
    if Num_items < 10:
     items_less_than_10[product_number] = Num_items
print(f"for items that we have less than 10 in stuck,here is there ID:{ items_less_than_10}")

#logic for invetory price
inventory_price.value = Num_items * price_of_items 
inv_file.save("inventory_with_price_value.xlsx")