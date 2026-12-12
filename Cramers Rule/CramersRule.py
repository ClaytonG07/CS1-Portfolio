#CramersRule.py
"""This program uses Cramer's Rule to solve a linear system."""
def det3(matrix):
    det = (matrix[0][0]*((matrix[1][1]*matrix[2][2]) - (matrix[1][2]*matrix[2][1]))) - (matrix[0][1]*((matrix[1][0]*matrix[2][2]) - (matrix[1][2]*matrix[2][0]))) + (matrix[0][2] * ((matrix[1][0]*matrix[2][1]) - (matrix[1][1]*matrix[2][0])))
    det = float(det)
    return det

def uni_sol(determinates):
    uni_sol = []
    for i in range(0,3):
        det_temp = (determinates[i]/determinates[3])
        uni_sol.append(det_temp)
    return uni_sol

print("This program uses Cramer's Rule to solve a linear system.")
print("Enter each of 3 linear equations as four integers separated by a space.")
print("For example, x - 2y + 3z = 4 should be entered as 1 -2 3 4")
print()
row00, row01, row02, coeff0 = input("enter row 1").split()
row10, row11, row12, coeff1 = input("enter row 2").split()
row20, row21, row22, coeff2 = input("enter row 3").split()
print()

row00 = float(row00) #a
row01 = float(row01) #b
row02 = float(row02) #c
row10 = float(row10) #d
row11 = float(row11) #e
row12 = float(row12) #f
row20 = float(row20) #g
row21 = float(row21) #h
row22 = float(row22) #i
coeff0 = float(coeff0)
coeff1 = float(coeff1)
coeff2 = float(coeff2)

matrix_A = [[row00, row01, row02],
          [row10, row11, row12],
          [row20, row21, row22]]

detA = det3(matrix_A)

matrix_x = [[coeff0, row01, row02],
          [coeff1, row11, row12],
          [coeff2, row21, row22]]

detX = det3(matrix_x)

matrix_y = [[row00, coeff0, row02],
          [row10, coeff1, row12],
          [row20, coeff2, row22]]

detY = det3(matrix_y)

matrix_z = [[row00, row01, coeff0],
          [row10, row11, coeff1],
          [row20, row21, coeff2]]
detZ = det3(matrix_z)

dets = [detX, detY, detZ, detA]

if detA == 0:
    print("No unique solution to this linear system")
else:
    print(f"The system has unique solution, {uni_sol(dets)}")
