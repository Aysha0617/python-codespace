def merge_and_sort(list1, list2):
    # Merge the two lists
    merged_list = list1 + list2
    
    # Sort the merged list in ascending order
    merged_list.sort()
    
    return merged_list

# Test the program
list1 = [23, 89, 12, 56]
list2 = [45, 78, 34]
sorted_merged_list = merge_and_sort(list1, list2)

print(f"The merged and sorted list is: {sorted_merged_list}")
