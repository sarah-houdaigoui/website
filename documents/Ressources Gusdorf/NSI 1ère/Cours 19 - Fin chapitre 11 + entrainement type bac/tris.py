### Tri par insertion ###
def tri_insertion(t) :
    j = 1
    while j <= len(t)-1 :
        i = j-1
        k = t[j]
        while i >=0 and t[i]>k :
            t[i+1] = t[i]
            i = i-1
        t[i+1] = k
        j = j+1
    return t

t = [12, 18, 5, 7, 4]
print(tri_insertion(t))

### Tri par sélection ###
def tri_selection(t) :
    i = 0
    while i < len(t)-1 :
        j = i+1
        min = i
        while j <= len(t)-1 :
            if t[j]<t[min] :
                min = j
            j = j+1
        if min != i :
            t[i], t[min] = t[min], t[i]
        i = i+1
    return t

t = [12, 18, 5, 7, 4]
print(tri_selection(t))
