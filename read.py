# 1. we will first learn how to read image and text in open cv
import cv2 as cv

#IMAGE#

img = cv.imread('the-straw-hats-pirates-in-front-of-wanted-posters.avif')

img = cv.imread('images/luffy.jpg')

cv.imshow('Luffy', img)

cv.waitKey(0)

#VIDEO#

# capture = cv.VideoCapture('videos/nature.mp4')

# while True:
#     isTrue, frame = capture.read()
#     cv.imshow('Video', frame)

#     if(cv.waitKey(20) & 0xFF==ord('d')):break

#     # error: (-215:Assertion failed)

# capture.release()
# cv.destroyAllWindows()
