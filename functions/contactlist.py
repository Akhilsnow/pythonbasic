dict1={}

def create_contact():
    name=input('enter the name:')
    phone=input('enter the phone number:')
    dict1[name]=phone
    print('contact saved successfuly')


def update_contact():
    name=input('enter the contact name')
    if name in dict1:
        phone=input('enter the new phone number')
        dict1[name]=phone
        print('contact updated successfully')
    else:
        print('contact not found')

def search_contact():
    name=input('enter name to search')
    if name in dict1:
        print("the contact number is: {dict1[name]}")
    else:
        print('not found')

def delete_contact():
    name=('enter the name to delete')
    if name in dict1:
        del dict1[name]
        print('contact delete successfully')
    else:
        print('not in contact')


def menu():
   
    print('1.create contact')
    print('2.update contact')
    print('3.search contact')
    print('4.delete a contact')
    print('5.exit')

    choice=input('enter a choice (1-5))')

    if choice=='1':
      create_contact()
    elif choice=='2':
      search_contact()
    elif choice=='3':
       update_contact() 
    elif choice=='4':
       delete_contact()
    elif choice=='5':
       print('goodbye')
       
    





