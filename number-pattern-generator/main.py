# Number Pattern Generator - freeCodeCamp Python lab
# https://www.freecodecamp.org/learn/python-v9/lab-number-pattern-generator/build-a-number-pattern-generator

# TODO: paste solution here
def number_pattern(n):
    pattern_str = ""
    if not isinstance(n, (int)):
        return "Argument must be an integer value."
    if n <=0:
        return "Argument must be an integer greater than 0."
    for i in range(1,n+1):
        if i != n:          
            pattern_str = pattern_str + str(i) + " "
        else:
            pattern_str = pattern_str + str(i)


    return pattern_str
print(number_pattern(4))
