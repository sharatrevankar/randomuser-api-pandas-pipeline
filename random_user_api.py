"""RandomUser API
Below are Get Methods parameters that we can generate.
get_cell()
get_city()
get_dob()
get_email()
get_first_name()
get_full_name()
get_gender()
get_id()
get_id_number()
get_id_type()
get_info()
get_last_name()
get_login_md5()
get_login_salt()
get_login_sha1()
get_login_sha256()
get_nat()
get_password()
get_phone()
get_picture()
get_postcode()
get_registered()
get_state()
get_street()
get_username()
get_zipcode() 

To start using the API you can install the randomuser library running the pip install command.
"""
from randomuser import RandomUser
import pandas as pd
print(type(RandomUser))

#First, we will create a random user object, r.(generator object)
r = RandomUser()

some_list = r.generate_users(1)
print((some_list))
'''The "Get Methods" functions mentioned at the beginning of this notebook, 
can generate the required parameters to construct a dataset. For example, to get full name, we call get_full_name() function.'''

name = r.get_full_name()
# print(type(name))
# print((name))
# Let's say we only need 10 users with full names and their email addresses. We can write a "for-loop" to print these 10 users.
for user in some_list:
    print(user.get_full_name()," ",user.get_email())

#In this Exercise, generate photos of the random 10 users.
for u in some_list:
    print(u.get_picture())
'''To generate a table with information about the users, 
we can write a function containing all desirable parameters. 
For example, name, gender, city, etc. The parameters will depend on the requirements of the test to be performed. We call the Get Methods, listed at the beginning of this notebook. 
Then, we return pandas dataframe with the users.'''
def get_users():
    users=[]
    for user in RandomUser.generate_users(10):
        users.append({"Name":user.get_full_name(),"Gender":user.get_gender(),"City":user.get_city(),"State":user.get_state(),"Email":user.get_email(), "DOB":user.get_dob(),"Picture":user.get_picture()})
    #print(users)
    return pd.DataFrame(users)

a=get_users()
print(a.to_string())
