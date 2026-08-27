# rescalling and resizing image and videos in open cv

import cv2 as cv

# img = cv.imread('images/luffy.jpg')
# cv.imshow('Luffy', img)

# cv.waitKey(0) 

def rescaleFrame(frame, scale=0.75):
#alredy existing video
    width = int(frame.shape[1]*scale)
    height = int(frame.shape[0]*scale)

    dimensions = (width, height)

    return cv.resize(frame, dimensions, interpolation=cv.INTER_AREA)

def changeRes(width,height):
    #Live video
    capture.set(3, width)
    capture.set(4, height)

#Reading Videos
capture = cv.VideoCapture('videos/nature.mp4')

while True:
    isTrue, frame = capture.read()

    frame_resized = rescaleFrame(frame, scale=0.2)

    cv.imshow('Video', frame)
    cv.imshow('Video Resized', frame_resized)

    cv.imshow('Video', frame)

    if cv.waitKey(20) & 0xFF==ord('d'):
        break;

capture.release()
cv.destroyAllWindows()