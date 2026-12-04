def format_string(name, age):
    if name == "" or age == "":
        return "Invalid input"

    formated_name = name.title()
    formated_age = str(age)
    return f"result: {formated_name} is {formated_age} years old"

print(format_string("john doe", 30))