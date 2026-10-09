def dotproduct(a,b):                           #calculate 2 vector's dot product
    s=0
    for i in range(0,len(a)):
        s=s+a[i]*b[i]
    return s
def norm(a):                                         #find the find the norm of the vector
    s=0
    for i in range(0,len(a)):
        s=s+a[i]**2
    s=s**0.5
    return s
def cosine_similarity_function(a,b):                  #a and b should be array
    dp=dotproduct(a,b)                                          #1.0 means cos(x)=1 and x=0,where x is the degree of angle between 2 vectors
    na=norm(a)
    nb=norm(b)
    s=dp/(na*nb)
    return s
#example:
#list1=[1,2,3]
#list2=[1,2,3]
#print(cosine_similarity_function(list1,list2))
#should have the output 1.0