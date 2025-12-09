products = ["  LAPTOP ", "phone  ", "  Tablet", "CAMERA  "]
result = list(map(lambda p: p.strip().title(), products))
print(result)