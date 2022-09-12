import numpy as np
import matplotlib.pyplot as plt
import random
from tkinter import *

amount = 0


def main():
    root = Tk()

    root.geometry('500x500')

    def foo(check_amm):
        try:
            global amount
            global lst
            global x
            check_amm = Arr_amm.get()
            check_amm = int(check_amm)

            if check_amm > 100:
                Arr_amm3 = Label(root, width=25, height=1, font=("Helvetica", 15), bd=7,
                                 text="Enter a digit less then 100")
                Arr_amm3.place(x=100, y=20)

            elif check_amm < 10:
                Arr_amm3 = Label(root, width=25, height=1, font=("Helvetica", 15), bd=7,
                                 text="Enter a digit more than 10")
                Arr_amm3.place(x=100, y=20)

            else:
                amount = check_amm
                Arr_amm3 = Label(root, width=25, height=1, font=("Helvetica", 15), bd=7,
                                 text="Entered")
                Arr_amm3.place(x=100, y=20)

            lst = []
            for i in range(int(amount)):
                lst.append(i + 1)

            lst = random.sample(lst, len(lst))
            x = np.arange(0, int(amount), 1)


        except ValueError:
            Arr_amm3 = Label(root, width=25, height=1, font=("Helvetica", 15), bd=7,
                             text="Enter a digit")
            Arr_amm3.place(x=100, y=20)
            return False



    Arr_amm = Entry(root, width=15, font=("Helvetica", 30), bd=7)
    Arr_amm.pack(padx=0, pady=90)

    Arr_amm2 = Label(root, width=25, height=1, font=("Helvetica", 15), bd=7, text="Enter integer between 10-100")
    Arr_amm2.place(x=100, y=50)
    Arr_button = Button(root, height=1, width=6, font=("Helvetica", 17), text="Enter", bd=7, command=lambda: foo(Arr_amm))
    Arr_button.place(x=330, y=90)

    btn1 = Button(root, text='Bubble Sort', bd='7', command=bubbleclick, height=5, width=30)
    btn1.place(x=15, y=175)
    btn2 = Button(root, text='Merge Sort', bd='7', command=mergeclick, height=5, width=30)
    btn2.place(x=15, y=275)
    btn3 = Button(root, text='Insertion Short', bd='7', command=insertionclick, height=5, width=30)
    btn3.place(x=250, y=175)
    btn4 = Button(root, text='Shell Sort', bd='7', command=shellclick, height=5, width=30)
    btn4.place(x=250, y=375)
    btn5 = Button(root, text='Quick Sort', bd='7', command=quickclick, height=5, width=30)
    btn5.place(x=15, y=375)
    btn6 = Button(root, text='Heap Sort', bd='7', command=heapclick, height=5, width=30)
    btn6.place(x=250, y=275)

    root.mainloop()


lst = []
for i in range(int(amount)):
    lst.append(i + 1)

lst = random.sample(lst, len(lst))
x = np.arange(0, int(amount), 1)


def bubbleclick():
    bubble(random.sample(lst, len(lst)))


def mergeclick():
    merge_sort(random.sample(lst, len(lst)), 0, len(random.sample(lst, len(lst))) - 1)


def insertionclick():
    insertionSort(random.sample(lst, len(lst)))


def shellclick():
    shellSort(random.sample(lst, len(lst)))


def heapclick():
    Heap_Sort(random.sample(lst, len(lst)))


def quickclick():
    quickSort(random.sample(lst, len(lst)), 0, len(random.sample(lst, len(lst))) - 1)


def bubble(number_list):
    for i in range(len(number_list)):
        for j in range(0, len(number_list) - i - 1):
            if lst[j] > lst[j + 1]:
                lst[j], lst[j + 1] = lst[j + 1], lst[j]
            plt.title("Bubble Sort", fontsize=25, color='red')
            plt.bar(x, lst)
            plt.pause(0.000000000000000001)
            plt.clf()

    plt.show()
    return True


def merge_sort(number_list, left, right):
    if left >= right:
        return

    mid = (left + right) // 2

    plt.title("Merge Sort", fontsize=25, color='red')
    plt.bar(x, number_list)
    plt.pause(0.000001)
    plt.clf()

    merge_sort(number_list, left, mid)
    merge_sort(number_list, mid + 1, right)

    plt.title("Merge Sort", fontsize=25, color='red')
    plt.bar(x, number_list)
    plt.pause(0.000001)
    plt.clf()

    merge(number_list, left, right, mid)

    plt.title("Merge Sort", fontsize=25, color='red')
    plt.bar(x, number_list)
    plt.pause(0.000001)
    plt.clf()


def merge(number_list, left, right, mid):
    lft_copy = number_list[left:mid + 1]
    rgt_copy = number_list[mid + 1:right + 1]

    l_count, r_count = 0, 0
    sorted_counter = left

    while l_count < len(lft_copy) and r_count < len(rgt_copy):
        if lft_copy[l_count] <= rgt_copy[r_count]:
            number_list[sorted_counter] = lft_copy[l_count]
            l_count += 1
        else:
            number_list[sorted_counter] = rgt_copy[r_count]
            r_count += 1
        sorted_counter += 1

    while l_count < len(lft_copy):
        plt.title("Merge Sort")
        number_list[sorted_counter] = lft_copy[l_count]
        l_count += 1
        sorted_counter += 1

    while r_count < len(rgt_copy):
        number_list[sorted_counter] = rgt_copy[r_count]
        r_count += 1
        sorted_counter += 1
    return True


def insertionSort(number_list):
    for i in range(1, len(number_list)):

        key = number_list[i]
        j = i - 1
        while j >= 0 and key < number_list[j]:
            plt.title("Insertion Sort", fontsize=25, color='red')
            plt.bar(x, number_list)
            plt.pause(0.00001)
            plt.clf()
            number_list[j + 1] = number_list[j]
            j -= 1
        number_list[j + 1] = key
    return True



def shellSort(number_list):
    n = len(number_list)
    h = n // 2
    while h > 0:
        for i in range(h, n):
            t = number_list[i]
            j = i
            while j >= h and number_list[j - h] > t:
                plt.title("Shell Sort", fontsize=25, color='red')
                plt.bar(x, number_list)
                plt.pause(0.00001)
                plt.clf()
                number_list[j] = number_list[j - h]
                j -= h

            number_list[j] = t
        h = h // 2
    plt.bar(x, number_list)
    plt.pause(0.00001)
    plt.clf()
    return True



def heapify(array, a, b):
    largest = b
    l = 2 * b + 1
    root = 2 * b + 2

    if l < a and array[b] < array[l]:
        largest = l

    if root < a and array[largest] < array[root]:
        largest = root

    # Change root
    if largest != b:
        array[b], array[largest] = array[largest], array[b]
        heapify(array, a, largest)


# sort an array of given size
def Heap_Sort(number_list):
    a = len(number_list)

    # maxed..
    for b in range(a // 2 - 1, -1, -1):
        heapify(number_list, a, b)
        plt.title("Heap Sort", fontsize=25, color='red')
        plt.bar(x, number_list)
        plt.pause(0.00001)
        plt.clf()

    # extract elements
    for b in range(a - 1, 0, -1):
        number_list[b], number_list[0] = number_list[0], number_list[b]  # swap
        heapify(number_list, b, 0)
        plt.title("Heap Sort", fontsize=25, color='red')
        plt.bar(x, number_list)
        plt.pause(0.00001)
        plt.clf()
    return True



def partition(arr, low, high):
    i = (low - 1)  # index of smaller element
    pivot = arr[high]  # pivot

    for j in range(low, high):
        plt.title("Quick Sort", fontsize=25, color='red')
        plt.bar(x, arr)
        plt.pause(0.00001)
        plt.clf()

        # If current element is smaller than or
        # equal to pivot
        if arr[j] <= pivot:
            # increment index of smaller element
            i = i + 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    plt.title("Quick Sort", fontsize=25, color='red')
    plt.bar(x, arr)
    plt.pause(0.00001)
    plt.clf()
    return i + 1


# Function to do Quick sort
def quickSort(arr, low, high):
    if low < high:
        # pi is partitioning index, arr[p] is now
        # at right place
        pi = partition(arr, low, high)

        # Separately sort elements before
        # partition and after partition
        quickSort(arr, low, pi - 1)
        quickSort(arr, pi + 1, high)
    return True




if __name__ == '__main__':
    main()
