from tkinter import filedialog
#Import filedialog so the user can choose a file manually instead of hardcoding a path

base_price = 32709  #Store base price so every property calculation starts from the same standard value
per_bedroom = 45223     #Store value per bedroom so properties with more bedrooms increase in price

per_bathroom = 14500    #Store value per bathroom so additional facilities are reflected in the final price
per_square_foot = 115       #Store price per square foot so property size affects the total value
kilometres_from_city = -2000    #Store distance adjustment so properties further from the city decrease in value

#Store condition values so the final price reflects the age and condition of the property
conditions = {"New":26000, "Old":-18000, "Renovated":12000} 

#This function calculates the total property price using input data and pricing factors
#so the price can be estimated consistently for each property
def price_process(size, bedrooms, bathrooms, location, age, base_price, per_bedroom, per_bathroom, per_square_foot, kilometres_from_city):

    if age < 10: 
        con = "New"
    elif age > 39: 
        con = "Old"
    else:
        con = "Renovated" 
        
#Print property summary so user can check data is correct before calculation
    print(f"{con} property offering {size} sq. ft of living space with {bedrooms} bedrooms and {bathrooms}")
#Combine all pricing factors so the final price reflects size, rooms, location, and condition
    total_price = (base_price + (bedrooms * per_bedroom) + (per_square_foot * size) + (kilometres_from_city * location)+conditions[con])
    
    return total_price      #Return result so it can be displayed or reused

file_path = filedialog.askopenfilename()    #Ask user to select file so program can work with different datasets
with open(file_path, "r", newline="") as f: 
    next(f)     #Skip header row so only actual data is processed
    
    for line in f:  #I loop through each line in the file so each property can be processed individually
        
        print(line)     #Print raw data so it is easier to debug and check file reading
#Split row into values so each can be converted and used in calculation
        size_sqft, bedrooms, bathrooms, distance_to_city_km, age_years = line.strip().split(",")

#Pass all values as parameters so function does not depend on global variables
        total = price_process(int(size_sqft), int(bedrooms), int(bathrooms), float(distance_to_city_km), int(age_years), base_price, per_bedroom, per_bathroom, per_square_foot,kilometres_from_city)
# Print final price so user can see the result for each property        
        print(f"Price: £{total}")
        
        # value = line.strip().split(",")



