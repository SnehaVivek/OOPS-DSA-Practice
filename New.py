# Merge sorting using recursion
def Merge(list8,start,mid,last):
    i= start
    j = mid+1
    ans=[]
    while(i<=mid and j<=last):
        if(list8[i]<list8[j]):
            ans.append(list[i])
            i+=1
        elif(list8[i]>list8[j]):
            ans.append(list8[j])
            j+=1
        elif(list8[i]==list8[j]):
            ans.append(list8[i])
            ans.append(list8[j])
            i+=1
            j+=1
def MergeSort(list8,start,last):
    if(start>=last):
        return
    mid = start + (last-start)//2
    MergeSort(list8,start,mid)
    MergeSort(list8,mid+1,last)
    Merge(list8,start,mid,last)
    return
l0=[1,5,6,7,3,8,0,2,5]
print(MergeSort(l0,0,len(l0)))