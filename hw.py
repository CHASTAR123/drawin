import cv2
import numpy as np

image1 = cv2.imread('images/dorae.png')
image2 = cv2.imread('images/flower.png')

print(image1.shape,image2.shape)

image2 = cv2.resize(image2,(172, 129))
cv2.imwrite('flower.png', image2)
image2 = cv2.imread('flower.png')
weighted = cv2.addWeighted(image1, 0.7, image2, 0.8, 0 )

cv2.imshow('Addition', weighted)
cv2.imwrite('doraflr.png', weighted)
cv2.waitKey()

sub = cv2.subtract(image1, image2)
cv2.imshow('Subtraction', sub)
cv2.imwrite('doraflrsub.png', sub)
cv2.waitKey()


image3 = cv2.imread('spideyman.jpg')
#erosion
kernel = np.ones((9,9), np.uint8)
print(kernel)

erosion = cv2.erode(image3, kernel)
cv2.imshow('Erosion', erosion)  
cv2.imwrite('dog.png', erosion)
cv2.waitKey()

image3 = cv2.imread('spideyman.jpg')
gaussian = cv2.GaussianBlur(image3,(7,7), 0)
cv2.imwrite('gblur.png', gaussian)
cv2.imshow('gaussianblur', gaussian)
cv2.waitKey()
image3 = cv2.imread('spideyman.jpg')
bilateral = cv2.bilateralFilter(image3, 9, 75, 75)
cv2.imwrite('bBlur.png', bilateral)
cv2.imshow('bilateralBlur', bilateral)
cv2.waitKey()
image3 = cv2.imread('spideyman.jpg')
bilateral = cv2.medianBlur(image3,5)
cv2.imwrite('mBlur.png', bilateral)
cv2.imshow('medianBlur', bilateral)
cv2.waitKey()

image3 = cv2.imread('spideyman.jpg')
borderd_img = cv2.copyMakeBorder(image3,10,20,30,40, cv2.BORDER_CONSTANT, value = 1)
cv2.imwrite('border1.png', borderd_img)
cv2.imshow('border', borderd_img)
cv2.waitKey()

image3 = cv2.imread('spideyman.jpg')
borderd_img2 = cv2.copyMakeBorder(image3,10,20,30,40, cv2.BORDER_REFLECT, value = 1)
cv2.imwrite('border2.png', borderd_img2)
cv2.imshow('border2', borderd_img2)
cv2.waitKey()