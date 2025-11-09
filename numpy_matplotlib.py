# ---------- NUMPY BASICS ----------
import numpy as np

array1 = np.array([[1,2,3,4],[1,2,3,4]])
print(array1.size)
print(array1)

matrix1 = np.array([[1,2,3,4],[1,2,3,4],[1,2,3,4]])
matrix2 = np.array([[1,2,3,4],[1,2,3,4],[1,2,3,4]])
add = matrix1 + matrix2
print(add)

# ---------- ARRAY OPERATIONS ----------
new_array = matrix1.flatten()
another_array = matrix1.reshape(2,6)
print(another_array)
print(np.sum(new_array))
print(np.mean(new_array))
print(np.median(new_array))
print(np.sqrt(new_array))
print(np.std(new_array))

angles = [0, np.pi/4, np.pi/2]
print(np.sin(angles))

matrix1 = np.array([[1,2,3,4],[1,2,3,4],[1,2,3,4]])
print(matrix1.T)
print(np.max(matrix1))
print(np.min(matrix1))

# ---------- VECTOR DOT PRODUCT ----------
vector1 = np.array([1,2])
vector2 = np.array([3,2])
print(np.dot(vector1, vector2))

# ---------- SIMPLE MOVIE RECOMMENDER ----------
movies = {
    "dabang":[8,4,6],
    "munna bhai mbbs":[2,9,3],
    "pk":[1,9,7],
    "kgf":[9,3,4],
    "titanic":[1,2,9],
    "purna bahadur ko sarangi":[1,1,2],
    "pushpa":[7,6,5],
    "kalki":[7,4,6]
}

movies_names = list(movies.keys())
movies_features = list(movies.values())

action = int(input("enter your action preference (0-10): "))
comedy = int(input("enter your comedy preference (0-10): "))
romance = int(input("enter your romance preference (0-10): "))

user = np.array([action, comedy, romance])
similarity = np.dot(movies_features, user)
index = np.argmax(similarity)
print("the movie you will like is", movies_names[index])

# ---------- MATPLOTLIB BASICS ----------
import matplotlib.pyplot as plt

# Example:
# names = ["Ram","Shyam","Hari","Sita","Rita"]
# age = [1,2,3,4,5]
# plt.bar(names, height=age)
# plt.title("Kids and their Age")
# plt.xlabel("Names")
# plt.ylabel("Age")
# plt.show()
