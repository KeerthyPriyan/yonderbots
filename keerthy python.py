

#2. reverse the number

'''a=str(input("enter number"))
print(a[::-1])'''


#3. Frequent element

'''frequent=list(map(int, input("enter the elements").split()))
print("frequent elements are:")
for i in frequent:
    if frequent.count(i) > 1:
        print(i)'''


#5. prime

'''prime=int(input("enter number"))
if prime==0:
    print("not prime")

elif prime==1:
    print("not prime")

else:
    for i in range(2, prime):
        if(prime%i==0):
            print("Not prime")
            break
        else:
            print("prime")'''

            
#6. duplicate

'''duplicate=list(map(int, input("enter").split()))

print("Duplicate elements are:")
for i in duplicate:
    if duplicate.count(i) > 1:
        print(i)       
        duplicate.remove(i)
print("List after removing duplicates:")
print(duplicate)'''


#9. second largest

'''second_largest=list(map(int, input("Enter : ").split()))

second_largest.sort()
print("Second largest number is:", second_largest[-2])'''


#10.vowels

'''vowels_count=str(input("Enter a string: "))
vowels = "aeiouAEIOU"
count = 0
for char in vowels_count:
    if char in vowels:
        count = count+1
print("Number of vowels in the string:", count)'''


#12. Merge list

'''list1=list(map(int, input("enter input").split()))
list2=list(map(int, input("enter input").split()))

merge_list = list1 + list2
merge_list.sort()
print("Merged and sorted list:", merge_list)'''


#13. intersection

'''list1=list(map(int, input("enter input").split()))
list2=list(map(int, input("enter input").split()))

intersection = list(set(list1) & set(list2))
print("Intersection of the two lists:", intersection)'''


#15. string

'''print("You entered:", string)

ans = set()
for char in string:
    if string.count(char) == 1:
        ans.add(char)
print("Non-repeating characters:", ans)'''




