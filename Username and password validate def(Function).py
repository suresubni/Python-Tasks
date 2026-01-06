#Username and password validate def(Function)
username=("suresh_she_")
Password=("SureSH@0612")

u_name=input("Enter username:")
password=input("Enter password:")
def validate():
    
    if (u_name==username and password==Password):
        return "login successfully"
    else:
        return "Incorrect username or password"
a=validate()
print(a)
        
