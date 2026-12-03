def case_counts(s):
    upper = sum(1 for ch in s if ch.isupper())
    lower = sum(1 for ch in s if ch.islower())
    return upper, lower

u, l = case_counts("PyThOn PrOgRaMmInG")
print("Uppercase:", u, "| Lowercase:", l)
