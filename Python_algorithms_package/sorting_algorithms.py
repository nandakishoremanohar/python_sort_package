def bad_sort(lst):
    n = len(lst)
    for i in range(n):
        for j in range(i + 1, n):  
            if lst[i] > lst[j]: 
                lst[i], lst[j] = lst[j], lst[i]
    return lst      
            

def sort(lst):
    return sorted(lst)




      


