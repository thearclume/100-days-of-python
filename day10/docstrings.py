def format_name(f_name, l_name, age):
    
    """take first name, last name and age and return a formatted string"""
    print(f_name.title())
    print(l_name.title())

    return f"{f_name.title()} {l_name.title()} is {age} years old"

formatted_name = format_name("john", "doe", 30)

length = len(formatted_name)
