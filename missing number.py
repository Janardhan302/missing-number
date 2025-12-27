def missingNum(arr):
    n=len(arr)
    n=n+1
    total_Sum=(n*(n+1))//2
    Sum=0
    for i in range(len(arr)):
        Sum+=arr[i]
    return total_Sum-Sum
arr=[1,2,5,3,8,9,7,6]
print( missingNum(arr))
            
        
        