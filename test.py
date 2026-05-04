list1 = [1,2,3,4,5,6,7]

if len(list1) == 7:
    for i in list1:
        if i == 7:
            break
        print(i)
    else:
        print("Inside IF")

    
print("Outside IF")