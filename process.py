from preprocessing import Preprocessing
import cv2 as cv
import numpy as np

class Process:
    def PreprocessData(self, path, path_to):
        Collection = Preprocessing.GetData(self, path, path_to)
        Data = Collection[0]
        return Data
    """
    def ProcessData(self, image):

        
    def AllProcessed(self, absolute_path):
        AllData = self.PreprocessData(self, absolute_path)
        AllMatrixs = AllData[0]
        length = len(AllMatrixs)
        i = 0
        while i < length:
            matrix = np.array(AllMatrixs[i])
            matrix_shape = matrix.shape
            matrix_dt = matrix.dtype
            minvalue = matrix.min()
            maxvalue = matrix.max()
            self.ProcessData(self, matrix, matrix_shape, matrix_dt, minvalue, maxvalue)
    """