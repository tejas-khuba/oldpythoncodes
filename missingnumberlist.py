def findmissingnumber(nums):
    n= len(nums)+1
    natural_sum= int((n*(n+1))/2)
    actual_sum=sum(nums)
    missing_number=natural_sum-actual_sum
    return missing_number

input_list=[1,2,3,4,6,7,5,9]
missing_number=findmissingnumber(input_list)
print("The missing number is", missing_number)
print(tuple(input_list))