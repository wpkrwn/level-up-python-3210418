
example = [[[1,2,3],2,[1,3]],[1,2,3]]


indexes = []
path = []

def index_all(example, number, indexes, path):
    for i in range(len(example)):
      new_path = path + [i]
      if isinstance(example[i], list):
        index_all(example[i], number, indexes, new_path)
      else:
        if example[i] == number:
          indexes.append(new_path)

index_all(example, 2, indexes, path)
print(indexes)