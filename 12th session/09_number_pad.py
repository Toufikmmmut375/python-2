num_pad = ((1,2,3),
           (4,5,6),
           (7,8,9),
           ("*",0,"#"))

for row in num_pad:
#print(row) # to remove brackets
    for dial in row :
        print(dial , end = " ")  # o/p-->1 2 3  4 5 6 7 8 9 * 0 #

    print()        