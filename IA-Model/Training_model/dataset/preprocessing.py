import cv2 as cv
import numpy as np


class Preprocessing:
    
    def GetData(self, Path_Input, path_to):
        Img = cv.imread(Path_Input, 1)
        Img_Format_Black_White = self.GetBlackWhiteImg(self, Img)
        contours = self.Conc(self, Img_Format_Black_White)
        Data = []
        Positions = []
        for i, cnt in enumerate(contours):
            x, y, w, h = cv.boundingRect(cnt)
            center = [((x + w) / 2),((y + h) / 2) ]
            Positions.append(center)
            New_Img = Img[y: y + h, x: x + w]
            New_Img = self.ResizingToUse(self, New_Img)
            cv.imwrite(f"ImgResult{i}.png", New_Img)
            Data.append(New_Img)
            cv.imwrite(f"{path_to}img{i}.jpg", New_Img)
        collection = [Data, Positions]
        return collection

    def GetBlackWhiteImg(self, image):
        hsv = cv.cvtColor(image, cv.COLOR_BGR2HSV)
        #
        lower_black = np.array([0, 0, 0])
        upper_black = np.array([180, 255, 50])
        mask = cv.inRange(hsv, lower_black, upper_black)
        binary_output = cv.bitwise_not(mask)
        return binary_output

    def Conc(self, image):
        #
        _, th = cv.threshold(image, 127, 255, cv.THRESH_BINARY)
        contours, _ = cv.findContours(th, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_SIMPLE)
        return contours

    def ResizingToUse(self, image):
        x = image.shape[0]
        y = image.shape[1]
        R = x / y
        if x > 224 & y < 224:
            x = 224
            y = int(x / R)
        elif x < 224 & y > 224:
            y = 224
            x = int(y * R)
        elif x > 224 & y < 224:
            if R >= 1:
                x = 224
                y = int(x / R)
            else:
                y = 224
                x = int(y * R)
        image = cv.resize(image, (x, y))
        return image