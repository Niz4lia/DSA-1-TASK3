#initializing an array
arr=[1, 2, 3, 4, 5]
#taking target number input from user
target=int(input("Enter the target number: "))
#declaring empty list to store the found pairs
pairs=[]
#declaring variable to store lenght of array
n=len(arr)
#using nested loop
#outer loop goes through each element of array
for i in range(n):
    #inner loop starts from the next element of outer loop
    #this makes sure that there are no pairs with the repeated elements and the same pair is not counted twice
    for j in range(i+1, n):
        #checking if sum of the current pair is equal to the target number
        if arr[i]+arr[j] == target:
            #if the condition is true the pair is added to the list of found pairs
            pairs.append((arr[i],arr[j]))
#printing the pairs found
print("Pairs found: \n", pairs)