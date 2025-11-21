#Name: Ngangsi Isidore Mafain
#Course: Programming 1
#Department: Software Engineering

#places_in_a_list
places=["Canada", "USA", "Brazil", "United Kingdom" "Spain"]

#list in it's original order
print("Original list:")
print(places)
print()

#list in alphabetical using sorted
print ("Temporary alphabetical order:")
print.sorted(places)
print()

#list in reverse alphabetical order with original list unchanged
print("Original list after sorted():")
print(places)
print()

#Temporary reverse to change order of list
print.sorted(places,reverse=True)
print()

#list still in it's original order
print("Original list after reverse sorted:")
print(places)
print()

#Permanent reverse to change order of list
print("list after reverse:")
places.reverse()
print(places)
print()

#reverse to change order of list to original
print("list after reverse reversed:")
places.reverse()
print(places)
print()

#sort list permanently in alphabetical order
print("list after sort()(alphabetical):")
places.sort()
print(places)
print()

#sort list permanently in reverse alphabetical oreder
print("list after sort(reverse=True)(reverse alphabetical):")
places.sort(reverse=True)
print(places)
