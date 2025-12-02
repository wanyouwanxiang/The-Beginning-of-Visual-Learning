import cv2  #数据读取格式是BGR
import matplotlib.pyplot as plt  #绘图库接口数据包
import numpy as np  #基本的数值计算数据包
y1=80   #用于后续照片上文字的排列
img=cv2.imread("1.jpg")  #引入照片
imgcopy=img.copy()   
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)  #先把照片灰度
_,threshold=cv2.threshold(gray,180,255,cv2.THRESH_BINARY)  #把照片二值化处理
kernel = np.ones((5, 5), np.uint8)  
dilated = cv2.dilate(threshold, kernel, iterations=5)
contours,_=cv2.findContours(dilated, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

for num in contours:
    area=cv2.contourArea(num)
    theround=cv2.arcLength(num,True)
    print('Area:', area)
    #print('Perimeter:', theround)
    if area<8000 or area>15000:continue
    epsilon = 0.01 * cv2.arcLength(num, True)
    approx = cv2.approxPolyDP(num, epsilon, True)
    cv2.drawContours(imgcopy, [approx], -1, (255,0,0), 3)
    x, y, w, h = cv2.boundingRect(num)
    center_x = x + w // 2
    center_y = y + h // 2
    #print(f"({center_x}, {center_y})")
    cv2.circle(imgcopy, (center_x, center_y), 5, (255, 0, 0), -1)
    text = f'Center: ({center_x}, {center_y})\nPerimeter: {theround:.1f}\nArea: {area:.1f}\nzhanglei'
    lines = text.split('\n')
    for line in lines:  
      cv2.putText(imgcopy,line,(20,y1), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)
      y1+=40

cv2.imshow("first",threshold)
cv2.waitKey(0)
#cv2.imwrite("imgcopy3.jpg",imgcopy)