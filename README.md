### **Video Link**
- [Traffic.py demonstration](https://youtu.be/F39IIM1HfMs)

### **Test 1**
with my first test i went with the settings:
- **one** Conv2D layer | filter = 32(3,3)
- **one** MaxPooling2D layer | filter = (2,2)
- **one** Hidden layer | Units = 128 + Droput Layer (0.1)
- **two** Hidden layer | Units = 128

### Results 
`Loss = 0.2702  -  Accuracy = 0.9472`
- Pretty good results for the first run but there was still some room for improvement

### **Test 2** 
here i decided to add another hidden and MaxPool Layer while also tweeking with the pool size And the Dropout Layer hoping for an improvement in accuracy
- **one** Conv2D | filter = 32(3,3)
- **two** MaxPooling2D | filter = (4,4)
- **four** Hidden layer | Units = 128
- **one** Hidden layer | Units = 128 + Dropout layer (0.5)

### Results
`Loss = 1.2821  -  Accuracy = 0.6015`
- the results were a let down as they were not what i was hoping for, It showed that the setting was certainly insufficient to learn from the data set, probably due to the fact that one convolutional layer did not interpolate the image well enough

### **Test 3**
I then experimented by adding another convolutional layer to generalize the images better with filter 64(3,3) and remove a MaxPool layer  and reduce the dropout layer to 0.1
- **two** Conv2D | filter = 32(3,3) + 64(3,3)
- **one** MaxPooling2D | filter = (4,4)
- **five** Hidden layers | Unit = 128
- **one** Dropout (0.1)

### Results
`Loss = 0.1093  -  Accuracy = 0.9735`
- Amazing results! Having two convolutional layers helped to have a much better accuracy. The extra convolutional layer probably helped by making the images more clearer to the model.

### **Test 4**
Next i started again from scratch hoping to discover a more efficient model,I came up with the settings:
- Conv2D | filter = 32(3,3)
- MaxPooling2D | filter = (2,2)
- Conv2D | filter = 64(4,4)
- MaxPooling2D | filter = (2,2)
- Conv2D | filter = 32(3,3)
- **four** Hidden layers | Unit = 256
- Dropout layer (0.5)

### Results
`Loss = 0.1989  -  Accuracy = 0.9556`
- While not its not as accurate as the last test it is still considerably more time efficient
 and still a good result.

## And with that concluding my exploration of documentation and investigating different options in cv2 and tensorflow and seeing what results you get when you try them!
