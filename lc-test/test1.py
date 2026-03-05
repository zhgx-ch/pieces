
def targetnum(nums,target):
    i,j= 0,len(nums)-1
    while i<=j:
        m = (i+j)//2
        if target > nums[m]:
            i = m+1
        elif target < nums[m]:
            j= m-1
        else:
            return m
    return i


if __name__=="__main__":
    print(targetnum([1,3,5,6],2))