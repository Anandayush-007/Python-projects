# lists are mutable,
#  meaning you can change their content without changing their identity.
#  Here are some common list methods:

list2=["Anand","Apple","Banana",31,1,4.545,True]
list2.append("Orange")
print(list2)

list=[12,4,5,6,7,8]
(list.sort())
print(list)

my_list = [3, 1, 4, 2]
my_list.sort()  # This sorts the list in place
print(my_list)  # Output: [1, 2, 3, 4]

l1=[1,56,266,336,25,533,663,536]
l1.insert(4,464621)
# l1.reverse()
# l1.remove(25)
# l1.pop()
# l1.count(663)
print(l1)

# tuple are immutable,
# meaning once they are created, their content cannot be changed.
# Here are some common tuple methods:

tuple1=(1,2,3,4,5,6,7,8,9)
print(tuple1.count(5))
print(tuple1.index(7))