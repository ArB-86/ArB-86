train = [(1, 10), (2, 20), (3, 30)]
test = [(1, 10), (3, 30), (4, 40)]
overlap = set(train) & set(test)
print("Shared feature vectors:", sorted(overlap))
print("Test rows with a training match:",
      sum(row in set(train) for row in test))
