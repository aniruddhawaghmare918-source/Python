for i in range(0, 5):
    f = open(f"Data/sample_{i}.txt", "w")
    f.write(f"Hello {i}")
    f.close()