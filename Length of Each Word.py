sentences = ["hello world", "map and lambda", "ahmed is here"]
result = list(map(lambda s: list(map(lambda w: len(w), s.split())), sentences))
print(result)