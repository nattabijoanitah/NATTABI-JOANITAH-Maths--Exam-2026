import numpy as np 
# X= np.array([[25 , 2 ] , [5 , 26 ] , [3 , 7]])
# a)  generating the shape of X
# print(f"the shape of the above array is {X.shape} ")   #output is (3 , 2)

#  b) getting the transpose of the array
# print(f"the transpose of the array is {X.T} ")  #ouput is [[25 5 3 
                        # 2 26 7]]


# b ) generating a new n-darray
# X= np.array([[2 , 1],[3 , 2]])
# print(f"the new array  generated is {X}" )   #output is [[2 1]
                                                        # 3 2]

 # c) generating a new matrix A
A = np.array([[3 , 4] , [5 , 6 ] , [7 , 8]])
X= np.array([[2 , 1],[3 , 2]])
print(A)
print(X)
#  # multiplying matrix A and X
result =A @ X
print(result)

# # computing the inverse of matrices(A and X )
result = np.linalg.inv(result)
print(f"the inverse of the result of multiplication of matrices (A , X) is {result}")







