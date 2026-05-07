def search(arr, x, n):
  for i in range (0, n):
    if arr[i]==x:
      return i
      
  return -1
  
arr = [2, 3, 4, 5, 6, 7, 8]  
x = 8 
n = len(arr) 

result = search(arr, x, n)

print("The Array is", arr , "\n")

if result != -1:
  print("Element {} is found at index {} ".format(x, result))
else:
  print("Element {} not found".format(x))
    
