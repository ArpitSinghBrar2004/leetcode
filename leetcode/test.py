x=[3,2,4]
b=6
for i in range(len(x)):
    for j in range(i+1,len(x)):
        z=x[i]+x[j]
        if (z==b):
            print([i],[j])
            break