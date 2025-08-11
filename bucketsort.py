# num = [15, 1, 321, 10, 802, 2, 123, 90, 109, 11]
# print("Original : ")
# print(num)

# p = len(str(max(num)))

# radix = 0

# for _ in range(p):
#     radix -= 1
#     bucket = [[] for _ in range(10)]
    
#     for i in range(len(num)):
#         strnum = str(num[i])
#         if radix >= -(len(strnum)):
#             bucket[int(strnum[radix])].append(num[i])  
#         else: 
#             bucket[0].append(num[i])
        
        
#     final = []
#     for lst in bucket:
#         final.extend(lst)
            
    
#     num = final
#     print("Pass : ", _ + 1)
#     print(final)
        

def bucketSort(nums):

    p = len(str(max(nums)))  

    for digit in range(p):
        bucket = [[] for _ in range(10)]

        for num in nums:
            place = (num // (10 ** digit)) % 10
            bucket[place].append(num)

        nums = []
        for lst in bucket:
            nums.extend(lst)


    return nums

nums = [15, 1, 321, 10, 802, 2, 123, 90, 109, 11]
print(bucketSort(nums)) 


