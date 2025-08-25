m=int(input())
p=int(input())
c=int(input())
first=m>=60 and p>=50 and c>=45 and m+p+c>=180
m_p=m+p>=120
c_p=c+p>=110
second=m_p or c_p
result=first or  second 
print(result)
