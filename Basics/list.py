print(".......List started......")
print()

# Array

countries = ["Austria", "Germany", "USA",]
#countries_2 = ["Swiss", "Brazil", "Russia"]

countries.append("Japan")

print(len(countries)) #Output: 3
print(countries[0]) #Output: Austria
print(countries[0:2]) #Gibt die ersten 2 Index aus (Austria Germany)

print(countries[-1]) #Output: Japan

#countries.insert(0, countries_2) 
print(countries)
print(countries[0]) 

countries.remove(countries[2]) # Germany wurde entfernt
print(countries)

#SortedArray
countries.reverse()
print(countries)

nums = [1, 7, 3, 5, 2]
nums.sort(reverse=True) #Rückwärts sortiert
print(nums)

#countries.sort() sortiert die Liste

sorted_nums = sorted(nums)
print(sorted_nums)
print(sum(sorted_nums))

# Finding values

print(2 in nums) #Output: True
print("England" in countries) #Output: False

 #looping Values

for country in countries:
    print(country)


for index, num in enumerate(nums):
    print(index, num)

# String 

country_str = " - ".join(countries)

print(country_str)

new_list = country_str.split(" - ")
print(new_list)