def swap(a, b):
  a,b=b,a
  return a,b

    # Add your code here

x, y = map(int, input().split())
x, y = swap(x, y)
print(x, y)