# taking total amount as input from user
Amount =int(input("Please Enter Amount for withdraw. :"))

note_1 = Amount//100
note_2 = (Amount%100)//50
note_3 = ((Amount%100)%50)//10

print("Notes of 100 Rupee: ", note_1)
print("Notes of 50 Rupee: ", note_2)
print("Notes of 10 Rupee: ", note_3)