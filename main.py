import numpy as np 
data_type = [('name','S15'),('class',int),('height',float)] 
students_details = [('Nandini', 10, 55.7), ('Sanchit', 12, 57.1), ('Aditya', 11, 56.45), ('Sagar', 12, 54.8)] 
students = np.array(students_details, dtype=data_type) 
print("Original array:", students) 
sorted_array = np.sort(students, order='height') 
print("Array sorted by height:", sorted_array)