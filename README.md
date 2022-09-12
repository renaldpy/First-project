# Sorting Algorithm Visualizer
### Video Demo:  <https://youtu.be/GKc9OZphlN4>
### Description:
A program that visualizes an array of different sorting methods that uses tkinter module as a user-interface and matplotlib library that takes in data and uses it to visualize the process with the usage of graphs

## Style
It uses the tkinter library to form a grid like structure of buttons and an input box at the top of the application similiar to of a calculater

However this was not the first design choice as that would be to create a menu which was to be displayed in the console/terminal but I decided otherwise as I wanted it to be more user friendly

`

    root = Tk()
    root.geometry('500x500')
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

    root.mainloop()`

This is the code that forms a grid of buttons and an input box, when executed It results into this:

![CALC](https://user-images.githubusercontent.com/93073809/189728183-34402625-e469-4bfd-8b9f-b3330909bd55.PNG)

When each of the individual button is pressed it results in a fuction being called which executes the sorting funcion and displayes a moving graph to showcase the algorithmic process of the sorting method

As shown here:

`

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

`

![BUB](https://user-images.githubusercontent.com/93073809/189729366-7f51899c-6bfc-4a8e-aa13-6a2ccbdbbe02.PNG)

The graph displayed to showcase the process





The function called by the other function eg.

`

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

`
As showcased here within the function matplotlib.pyplot is used within the loop to create an animation of the algorithmic process


## Libraries Used:
- matplotlib
- tkinter
- random
- numpy

## Inspiration
This project was inspired by the following video: <https://www.youtube.com/watch?v=kPRA0W1kECg&t=5s>
