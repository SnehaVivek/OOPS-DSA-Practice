# set and dictionaries

## SETS

# Revomve the duplicates from the set
list1 = [3,5,8,2,4,6,7,8,2,1,3,5,6,7,9,5,3,2,6,7,8,9,2]
set1 = set(list1)
print(set1)

# count number of unique elements in this list
print(len(set1))

# Add new element in the set
set1.add(100)
set1.add(24)
print(set1)

# Remove the set
set1.discard("hi")  # doesn't give error if the value in not there
set1.remove(3)      # gives error if the value in not there
print(set1)

# Set operations
set2 = {1,8,5,2,4}
set3 = {8,2,9,6}

# union 
print(set1.union(set2))
print(set1|set2)

# intersection
print(set1&set2)
print(set1.intersection(set2))

# difference
print(set1-set2)
print(set1.difference(set2))
print(set2-set1)
print(set2.difference(set1))

# symmetric differnce
print(set2^set1)
print(set2.symmetric_difference(set1))


## DICTIONARY

# Dictionaries type values
dict1 = {1:"abhi","hello":12,10.34:"hii","key":True}
print(dict1[1])
print(dict1)

# Add or update values in dictionaries
student = {1:"naman",2:"Sia",3:"Jia",4:"Rohit",5:"Aditiya"}
dict1[5]="yash"
dict1[2]="abhi"
print(dict1)

# Updating multiples values
dict1.update({1:"abhishek",10:"Priya"})
print(dict1)

# Remove the values from the dictionaries
dict1.pop(2)
del dict1[1]
print(dict1)

# To present in good way
for key,value in dict1.items():
    print(key,value)

# sum of two elements that represents or is equal the target
def twosum(nums, target):
    n = len(nums)
    dict1 = {}
    for i in range(n):
        rem = target - nums[i]
        if rem in dict1:
            return [dict1[rem], i]
        dict1[nums[i]] = i
nums = [1, 3, 5, 6, 2, 3, 6, 7]
target = 13
print("Sum of two elemtents that matches the target",twosum(nums, target))

# First unique charater
def firstunique(list):
    n = len(list)
    st = set({})
    ans = 0
    for i in range (n-1,-1,-1):
        if list[i] not in st:
            ans = i
            st.add(list[i])
    return ans
list = "leetcodelove"
print("Unique first value :",firstunique(list))

# check the anagram string
def isAnagram(s,t):
    freq = {}
    for i in s:
        if i is not freq:
            freq[i] = 1
        else :
            freq[i] +=1
    for i in t:
        if i is not freq:
            freq[i] = 1
        else:
             freq[i] -=1
    for i in freq.values():
        if i!=0:
            return False     
    return True
a = "naman"
b = "manna"
print("Is the two list a and b are anagram or not:",isAnagram(a,b))

# Group anagrams in the list
class anagram:
    def sortString(self, s):
        s = sorted(s)
        return "".join(s)
    def groupAnagrams(self, strs):
        dict1 = {}
        for s in strs:
            key = self.sortString(s)
            if key in dict1:
                dict1[key].append(s)
            else:
                dict1[key] = [s]
        return [v for v in dict1.values()]
obj = anagram()
strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
print(obj.groupAnagrams(strs))

# Longest substring without duplicate
class Solution:
    def lengthOfLongestSubstring(self, s):
        dict1 = {}
        left = 0
        max_len = 0
        for right in range(len(s)):
            if s[right] in dict1 and dict1[s[right]] >= left:
                left = dict1[s[right]] + 1
            dict1[s[right]] = right
            max_len = max(max_len, right - left + 1)
        return max_len
obj = Solution()
s = "abcabcbb"
print("Longest substring withou duplication:",obj.lengthOfLongestSubstring(s))
