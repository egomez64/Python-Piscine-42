ft_list = ["Hello", "tata!"]
ft_tuple = ("Hello", "toto!")
ft_set = {"Hello", "tutu!"}
ft_dict = {"Hello" : "titi!"}

# My code start !

# List modif : lists are ordered, changeable and duplicate members are allowed.
world = "World!"
try:
    ft_list[-1] = world # ft_list[-1] is used to acces to the last element of the list.
except IndexError:
    print("Error: issue with list!")

# Tuple modif : tuples are ordered, unchangeable and duplicate members are allowed.
try:
    new_tuple = list(ft_tuple) # cast tuple in list to be able to modify it.
    new_tuple.remove("toto!")
    ft_tuple = tuple(new_tuple)
    country = ("France!",) # means that we create a tuple "country" with only one element which is "France!"
    ft_tuple += country
except ValueError:
    print("Error: issue with tuple!")

# Set modif : sets are unordered, unchangeable, unindexed and duplicate members are not allowed.
try:
    ft_set.remove("tutu!")
    city = "Angouleme!"
    ft_set.add(city)
except KeyError:
    print("Error: issue with set!")

# Dict modif : dictionaries are ordered, changeable and duplicate members are not allowed.
try:
    campus = "42Angouleme!"
    ft_dict["Hello"] = campus
except Exception:
    print("Error: issue with dict")

# My code end !

print(ft_list)
print(ft_tuple)
print(ft_set)
print(ft_dict)