from project import *


for i in range(int(amount)):
    lst.append(i + 1)
lst = random.sample(lst, len(lst))

def test_bubble():
    assert bubble(lst) == True


def test_merge():
    merge_sort(random.sample(lst, len(lst)), 0, len(random.sample(lst, len(lst))) - 1)


def test_insertionSort():
    assert insertionSort(lst) == True


def test_shellSort():
    assert shellSort(lst) == True


def test_quickSort():
    assert quickSort(random.sample(lst, len(lst)), 0, len(random.sample(lst, len(lst))) - 1)


def test_heapSort():
    assert Heap_Sort(lst) == True


