#positional arguments v/s keyword arguments
#postional arguments are the arguments that need to be in the same order as the parameters in the function definition.
#keyword arguments are the arguments that are passed to the function with the parameter name and value, so the order does not matter.

def greet_with_name(name , location):
    print(f"hello {name}")
    print(f"what is it like in {location}?")

greet_with_name("John", "London")
greet_with_name(location="London", name="John")


# #postional argument syntax
# def greet_with_name(name , location):
#     print(f"hello {name}")
#     print(f"what is it like in {location}?")

#keyword arguments syntax looks like this




