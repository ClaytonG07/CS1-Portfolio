#Table&Triangle
"""
This Program takes a number of columns and rows and out puts a triangle and rectangle
using them as measurements 
"""

rows = int(input("How many Rows in table?"))
columns = int(input("How many columns in table?"))

if rows > 80:
    print("rows must be less than or equal to 80")
elif columns > 80:
    print("columns must be less than or equal to 80")
elif columns <=0:
    print("columns must be greater than 0")
elif rows <= 0:
    print("rows must be greater than 0")
else:
    print(f"this rectangle has {rows} rows and {columns} columns")

    for counter in range(rows): 
        for counter2 in range(columns): 
            print("*", end = "") 
        print()

    print(f"this triangle has {rows} rows")

    for counter in range(rows):
        n = 0
        while n < rows:
            print("*", end = "")
            n += 1
        rows -= 1
        print()    
    

