def full_name(f_name:str,l_name:str,age:int):
    name = f_name.title() + " " + l_name.title() + " Age: " + str(age)
    
    return name
print(full_name("john","doe",25))