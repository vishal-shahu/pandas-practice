# import numpy as np

# a = np.array([1, 2, 3])
# print(a)
# b = np.array([[9.0, 8.0, 7.0], [6.012, 5.055, 4.56]])
# # print(b)
# # get dimeension
# print(a.ndim)
# print(b.ndim)
# # get shape for ex:(2,3) means 2 rows and 3 columns
# print(a.shape)
# print(b.shape)
# # get data type
# print(a.dtype)
# print(b.dtype)
# # get item size
# print(a.itemsize)
# print(b.itemsize)
# # get total size , total number of elements in the array
# print(a.size)
# print(b.size)

# print(a.size * a.itemsize)
# print(b.size * b.itemsize)

# # get total size
# print(a.nbytes)
# print(b.nbytes)

# print(b[0, 1])  # get the first row and second column value

# c = np.random.random_sample(a.shape)
# print(c)

# d = np.full_like(
#     a, 4
# )  # np.full_like() creates a new array with the same shape and data type as an existing array, but fills it with a value you specify.

# print(d)

# e = np.eye(3)
# print(e )

import numpy as np

# a = np.array([1, 2, 3])
# b = np.array([[9.0, 8.0, 7.0], [6.012, 5.055, 4.56]])
# # c = np.random.random_sample(a.shape)
# # print(c)
# # # random integer values
# # f = np.random.randint(7, size=(3, 3))
# # print(f)

# # # repeat an array
# # arr = np.array([[1, 2, 3]])
# # r1 = np.repeat(arr, 3, axis=1)
# # print(r1)

# x = np.ones((5, 5))
# print(x)
# y = np.zeros((3, 3))
# print(y)

# x[1:4, 1:4] = y
# print(x)

# print(np.cos(a))
# print(np.sin(a))
# print(np.tan(a))

# # LINEAR ALGEBRA
# a = np.ones((2, 3))
# print(a)
# b = np.full((3, 2), 2)
# print(b)

# z = np.matmul(a, b)
# print(z)
# print(z.shape)  # shape of the matrix shape tells number of rows and column
# print(np.linalg.det(z))  # determinant of the matrix,if 2 by 2 matrix then it will solve like this ad-bc if [a,b \n c,d]


####STATISTICS
# stats = np.array([[1, 2, 3], [4, 5, 6]])
# print(stats)
# print(np.min(stats))  # minimum value in the array
# print(np.max(stats[0:1]))  # maximum value in the array
# print(np.mean(stats))  # mean value in the array


# # RECOGNIZE ARRAYS
# before = np.array([[1, 2, 3, 4], [5, 6, 7, 8]])
# print(before)
# after = before.reshape(8, 1)#The reshape() function in NumPy is used to change the shape or dimensions of an array without changing its original elements.
# print(after)

#  VERTICAL STACKING VECTORS
# h1 = np.ones((2, 4))
# h2 = np.zeros((2, 4))
# h3 = np.vstack((h1, h2))
# h4 = np.hstack((h1, h2))
# print(h3)
# print(h4)

# Miscellaneous
# load data from file
# import numpy as np
# z = np.genfromtxt("num_py.txt", delimiter=",")
# z.astype("int32")
# print(z)
# print(z.shape)

# boolean masking and advance indexing
# a = z[z > 10]
# print(a)
# a = np.array([1, 5, 8, 9, 2])
# a = np.any(z > 50, axis=0)

import numpy as np

# Creating a 2D array
a = np.array(
    [
        [1, 2, 3, 4, 5],
        [6, 7, 8, 9, 10],
        [11, 12, 13, 14, 15],
        [16, 17, 18, 19, 20],
        [21, 22, 23, 24, 25],
        [26, 27, 28, 29, 30],
    ]
)

print(a)
print(a[[0, 1, 2, 3], [1, 2, 3, 4]])
print(a[[0, 3, 4], 3:])
