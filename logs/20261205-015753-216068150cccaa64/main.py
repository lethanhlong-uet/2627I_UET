def index_of_k(arr, k) -> int:
  vitri=1
  for i in arr:
    if i == k:
      return vitri
    else:
      vitri+=1
  if vitri>len(arr):
    return('-1')
  


if __name__ ==  "__main__":
    arr = list(map(int, input().split()))
    k = int(input())
    print (index_of_k(arr, k))