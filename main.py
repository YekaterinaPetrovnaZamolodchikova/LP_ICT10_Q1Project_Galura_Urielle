from pyscript import display

# Restaurant Ordering System using Python Data Types (populates index.html)

# String
restaurant_name = "The Food Plates"
owner_name = "Urielle Galura"

# Integer
year_since = 2016

# Float
tax_rate = 0.07

# Booleans
has_delivery = True
is_dine_in = True
is_takeaway = False

# Lists
product_names = ["Mac and Cheese", "Shrimp", "Jalapeno Poppers", "Frozen Yogurt", "Pears"]
beverages = ["Margarita", "Shrimp Cocktail", "Antimatter (French Vanilla Coffee)", "Water"]

# Tuple
business_hours = ("Monday to Friday: 9 AM - 9 PM", "Saturday: 10 AM - 11 PM", "Sunday: 10 AM - 8 PM")

# Dictionary (menu prices)
menu = {
    "Mac and Cheese": 8.99,
    "Shrimp": 12.99,
    "Jalapeno Poppers": 6.99,
    "Frozen Yogurt": 4.99,
    "Pears": 3.99,
    "Margarita": 7.99,
    "Shrimp Cocktail": 9.99,
    "Antimatter (French Vanilla Coffee)": 2.99,
    "Water": 1.00
}

# Set
common_allergens = {"Dairy", "Gluten", "Nuts", "Shellfish"}

# Populate page
display(restaurant_name, target="name1")
display(f"Owner: {owner_name}", target="owner")
display(f"Since {year_since}", target="since")
display("Menu Pricelist", target="heading1")

# Products
display(product_names[0], target="prod1"); display(f"${menu['Mac and Cheese']:.2f}", target="price1")
display(product_names[1], target="prod2"); display(f"${menu['Shrimp']:.2f}", target="price2")
display(product_names[2], target="prod3"); display(f"${menu['Jalapeno Poppers']:.2f}", target="price3")
display(product_names[3], target="prod4"); display(f"${menu['Frozen Yogurt']:.2f}", target="price4")
display(product_names[4], target="prod5"); display(f"${menu['Pears']:.2f}", target="price5")

# Beverages (targets present in index.html)
display(beverages[0], target="bev1"); display(f"${menu['Margarita']:.2f}", target="bevPrice1")
display(beverages[1], target="bev2"); display(f"${menu['Shrimp Cocktail']:.2f}", target="bevPrice2")
display(beverages[2], target="bev3"); display(f"${menu['Antimatter (French Vanilla Coffee)']:.2f}", target="bevPrice3")
display(beverages[3], target="bev4"); display(f"${menu['Water']:.2f}", target="bevPrice4")

# Additional
display(f"Open: {business_hours[0]} - {business_hours[1]}", target="openingHours")
display(business_hours[1], target="closingHours")
display("Dine-in Available" if is_dine_in else "Dine-in Not Available", target="orderType")