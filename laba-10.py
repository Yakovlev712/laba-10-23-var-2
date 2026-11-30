def kth_smallest(lst, k):
    if k <= 0 or k > len(lst):
        raise ValueError("Invalid k")

    sorted_list = sorted(lst)

    return sorted_list[k - 1]
