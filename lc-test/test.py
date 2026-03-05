
def digitOneInNumber(num: int) -> int:
    digit, res = 1, 0
    high, cur, low = num // 10, num % 10, 0
    import pdb
    pdb.set_trace()
    while high != 0 or cur != 0:
        if cur == 0: res += high * digit
        elif cur == 1: res += high * digit + low + 1
        else: res += (high + 1) * digit
        low += cur * digit
        cur = high % 10
        high //= 10
        digit *= 10
    return res

def inventoryManagement(stock):
        """
        :type stock: List[int]
        :rtype: int
        """
        dict = {}
        res = None
        for i in range(0,len(stock)):
            if stock[i] in dict:
                dict[stock[i]] +=1
            else:dict[stock[i]] =1
        print(dict)

        for b in dict:
            if dict[b]>int(len(stock)/2):
                import pdb
                pdb.set_trace()
                res = b
        return res

def isValid(s):
    """
    :type s: str
    :rtype: bool
    """
    data_valid = {")":"(","}":"{","]":"["}
    cal = []
    for c in s:
        import pdb
        pdb.set_trace()
        if c in ["(","{","["]:
            cal.append(c)
        if c in [")","}","]"]:
            cal.pop(data_valid[c])
    if cal:return False
    else:
        return True
    
def pivotIndex(nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        if len(nums)==1:return 0
        if len(nums)==0:return -1
        for i in range(1,len(nums)):
            import pdb
            pdb.set_trace()
            if sum(nums[0:i])==sum(nums[i+1:]):return i
        return -1


def reverseWords(s): ##反转单词
        """
        :type s: str
        :rtype: str
        """
        s = s.strip()
        data = s.split(" ")
        cleaned_data = []
        for i in data:
            if i and i !=" ":
                cleaned_data.append(i.strip())
        import pdb
        pdb.set_trace()
        cleaned_data=cleaned_data[::-1]
        return " ".join(cleaned_data)

def addStrings( num1, num2): ##2个正整数的字符串相加
        """
        :type num1: str
        :type num2: str
        :rtype: str
        """
        res = ""
        i,j,carry = len(num1)-1,len(num2)-1,0
        while i>=0 or j >=0:
            n1 = int(num1[i]) if i >= 0 else 0
            n2 = int(num2[j]) if j >= 0 else 0
            tmp = n1 + n2 + carry
            import pdb
            pdb.set_trace()
            n = tmp %10
            carry = tmp //10
            res = str(n) + res 
            i,j = i-1,j-1
        return '1'+res if carry else res
if __name__=="__main__":
    #print(digitOneInNumber(11))
    #print(inventoryManagement([3,3,4]))
    #isValid("()")
    #pivotIndex([2,1,-1])

    #reverseWords("a good   example")
    addStrings("11","123")