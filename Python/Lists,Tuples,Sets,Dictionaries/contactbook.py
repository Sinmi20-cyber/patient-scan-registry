saved_phone_book = [{
    "name" : 'Ubong Abasiodion',
    "e-mail": 'ubonga2@gmail.com',
    "phone number": '09056748399'
},
{
    "name": "Jane Judith",
    "e-mail": "janejudith0923@gmail.com",
    "phone number": "08123453425"
},
{
    "name": "Okafor Janet",
    "e-mail": "okafor.janet@gmail.com",
    "phone number": "08045453212"
}]

# A.)
# Add Contact to Phonebook
# new_contact = {}
# print("Welcome to our E-phonebook. Please enter in your details below:  ")

# Adding contact name
# new_contactname = input('Please enter in your full name in the order (lastname firstname): ')
# new_contact['name'] = f"{new_contactname}"

# Adding contact email
# new_email = input('Please enter in your email address: ')
# new_contact['e-mail'] = f"{new_email}"

# Adding contact phone number
# new_phone_number = input('Please enter in your phone number: ')
# new_contact['phone number'] = f"{new_phone_number}"

# Adding the new contact dictionary to the phone book
# saved_phone_book.append(new_contact)
# print('Contact saved successfully!')

# B.)Search Contact in Phonebook
search_name = input('Please enter in the contact name: ')

for contact in range(len(saved_phone_book) - 1):
   contact_exists = search_name in saved_phone_book[contact].values()
   if contact_exists ==  True :
    print(f'Contact found! {search_name}\'s email is : {saved_phone_book[contact]['e-mail']} and phone number is: {saved_phone_book[contact]['phone number']}')
   else:
    print('Contact not found')

# C.)Delete Contacts in Phonebook
selected_number = input('Select 1 to delete a specific contact and 2 to delete the entire phonebook: ')
if selected_number == '1': 
    del_name = input('Please enter in the name to be deleted(lastname firstname): ')
    
else:
    del saved_phone_book 
    print('Phonebook successfully deleted!')
