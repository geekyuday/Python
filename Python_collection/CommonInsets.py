l1 = [1,5,5]
l2 = [3,4,5,5,10]
l3 = [5,5,10,20]

#TypeCastingm into sets
s1 = set(l1)
s2 = set(l2)
s3 = set(l3)

# join using intersection function
new_sets = s2.intersection(s1)
final_sets = new_sets.intersection(s3)

final_list = list(final_sets)
print(final_sets) 