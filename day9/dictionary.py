programming_dictionary = {"bug": "A problem with a program that prevents it from working correctly.", 
                          "function": "A piece of code that performs a specific task.",
                          "loop": "A sequence of instructions that is continually repeated until a certain condition is met."}
print(programming_dictionary["bug"])
print(programming_dictionary["function"])
print(programming_dictionary["loop"])

programming_dictionary["loop"] = "A sequence of instructions that is continually repeated until a certain condition is met."


empty_dictionary = {}




# #wipe an existing dictionary
# programming_dictionary = {}
# print(programming_dictionary)

# edit an item in a dictionary
programming_dictionary["bug"] = "A moth in your computer."
print(programming_dictionary["bug"])

## #loop through a dictionary
for thing in programming_dictionary:
    print(thing)
    print(programming_dictionary[thing])