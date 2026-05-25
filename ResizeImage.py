import cv2

class ResizeImage:
    """
    This class is used to resize the image as per the passed input width and height.
    """

    
   
    def __init__(self,inputFilePath,width,height,outputFilePath):
        """
            This is the constructor of the class. It is invoked automatically when the object is created. 

            @param: inputFilePath (String) This is the image path to be resize.
            @param: width (Interger) This is the width of the image to be resize.
            @param: height (Interger) This is the height of the image to be resize.
            @param: outputFilePath (String) This is the image path to be save after resize.
        """
        self.inputFilePath = inputFilePath
        self.width = width
        self.height = height
        self.outputFilePath = outputFilePath


    
    def __resize(self):
        """
            This is the private method.It has use different opencv method to 
            resize the image according the width and height. 
            This method also show the output image after resize.
        
        """
        try:
            img = cv2.imread(self.inputFilePath)
            if img is None:
                print(f"Error: Could not read image at '{self.inputFilePath}'. Please check the path.")
                return

            dimension = (self.width, self.height)
            resized = cv2.resize(img, dimension, interpolation=cv2.INTER_AREA)
            
            success = cv2.imwrite(self.outputFilePath, resized)
            if not success:
                print(f"Error: Failed to save the image to '{self.outputFilePath}'. Check permissions or path.")
                return
                
            print(f"Successfully resized and saved to {self.outputFilePath}")
            cv2.imshow('output', resized)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
        except Exception as Exp:
            print(f"An unexpected error occurred: {Exp}")

    def run(self):
        """
            This method is use to call the private method. It also prints the instruction to quit the output image window.
        """
        print("Press any key in the output image window to quit the program.")
        self.__resize()

if __name__ == '__main__':
    print("\nFor eg:  inputPath: /home/rukeshshrestha/Pictures/Screenshot_16.png")
    inputFilePath = input("Please enter the file path: ")
    
    try:
        print("\nFor eg:  width: 300")
        width = int(input("Please enter the width of the image to be resize: "))
        
        print("\nFor eg:  height: 300")
        height = int(input("Please enter the height of the image to be resize: "))
    except ValueError:
        print("Error: Width and height must be valid integer numbers.")
        exit(1)
        
    print("\nFor eg:  outputPath: /home/rukeshshrestha/Pictures/ResizeScreenshot_16.png")
    outputFilePath = input("Please enter the path to save the resize image: ")
    
    resize = ResizeImage(inputFilePath, width, height, outputFilePath)
    resize.run()







    


    

