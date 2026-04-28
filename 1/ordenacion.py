"""

Metodo de ordenacion burbuja

"""
"""
List = [3,28,108,4,2,10,20]


for i in range(len(List)-1):
    for j in range(len(List)-i-1):
        if(List[j] > List[j+1]):
            aux = List[j]
            List[j] = List[j+1]
            List[j+1] = aux

print(List)
"""

"""
Merge Sort
"""

l1 = [3,50,1]

def merge(l1):
    if len(l1) > 1:
        mid = len(l1) // 2
        L = l1[:mid]
        R = l1[mid:]

        merge(L)
        merge(R)

        i = j = k = 0

        while i < len(L) and j < len(R):
            if L[i] < R[j]:
                l1[k] = L[i]
                i += 1
            else:
                l1[k] = R[j]
                j += 1
            k += 1
        while i < len(L):
            l1[k] = L[i]
            i += 1
            k += 1
        while j < len(R):
            l1[k] = R[j]
            j += 1
            k += 1

merge(l1)
print(l1)