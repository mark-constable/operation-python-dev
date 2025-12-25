#Modify sum_even: Change print(final_sum) to return final_sum.
#Capture the Data: Outside the function, run my_money = sum_even([1, 2, 3, 4, 5, 6]).
#Use the Data: Write an if statement to check if my_money > 10.

def sum_even(numbers):
    final_sum = 0
    for x in numbers:
        if x%2 == 0:
            final_sum += x
    return final_sum
my_money = sum_even([1,2,3,4,5,6])
if my_money >10:
    print("You're rich!") 
else:
    

