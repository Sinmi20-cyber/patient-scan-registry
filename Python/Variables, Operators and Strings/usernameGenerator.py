import random

print('++++++++++++++++++++++')
print('USERNAME GENERATOR')
user_full_name = input('Please enter in your fullname (firstname, lastname) :  ')

# USERNAME GENERATOR SECTION
array_of_split_names = user_full_name.lower().split(' ')
first_initial = array_of_split_names[0][0]
last_name = array_of_split_names[1]
int_value = random.randint(1,10)

user_name = first_initial + last_name + str(int_value)
print(user_name)



# TEST SUBJECT
# user = 'MAR RY'
# split_user = user.split(' ')
# # print(split_user)
# print(''.join(split_user))