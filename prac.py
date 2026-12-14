def clean(names):

    left = 0
    for right in range(1,len(names)):
        if names[right] != names[left]:
            left = left + 1 
            names[left] = names[right]
    return names[:left +1]

names = ["John", "John", "Mary", "Mary", "Mary", "Steve", "Steve"]
count = clean(names)
print(count)
