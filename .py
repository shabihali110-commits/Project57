def tuple_product(t):
    product = 1

    for num in t:
        product *= num

    return product


# Example tuple
t = (2, 3, 4, 5)

print(tuple_product(t))