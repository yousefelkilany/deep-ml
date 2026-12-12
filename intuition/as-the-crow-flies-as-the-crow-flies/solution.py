def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    ans = 0
    for da,db in zip(a,b):
        ans += (da-db)**2
    return ans**.5
    # return ((a[0]-b[0])**2+(a[1]-b[1])**2)**.5
