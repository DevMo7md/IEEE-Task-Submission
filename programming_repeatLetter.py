
def repeatLetter(s, num):
    result = ''

    if type(num) != int or type(s) != str:
        return 'Error: num must be an integer and s must be a string'

    elif num < 1:
        return 'Error: num must greater than 0'

    for char in s:
        result += char * num
    return result
    

print(repeatLetter('Hi', 3))
print(repeatLetter('AB', 2))


