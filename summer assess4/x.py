import numpy as np
import cv2
pattern_size = (11, 6)
# 准备棋盘格标定板的世界坐标
objp = np.zeros((pattern_size[0] * pattern_size[1], 3), np.float32)
objp[:, :2] = np.mgrid[0:pattern_size[0], 0:pattern_size[1]].T.reshape(-1, 2)


objpoints = []  # 世界坐标
imgpoints = []  # 图像
images = ['1.jpg','2.jpg','3.jpg','4.jpg','5.jpg','6.jpg','7.jpg','8.jpg']

for fname in images:
    img = cv2.imread(fname)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    ret, corners = cv2.findChessboardCorners(gray, pattern_size, None)

    if ret == True:
        objpoints.append(objp)
        imgpoints.append(corners)

      
        cv2.drawChessboardCorners(img, pattern_size, corners, ret)

# 相机标定
ret, mtx, dist, rvecs, tvecs = cv2.calibrateCamera(objpoints, imgpoints, gray.shape[::-1], None, None)
op = np.array([(-7, -7, 0), (7, -7, 0), (-7, 7, 0), (7, 7, 0)], dtype=np.float32)
ip = np.array([(680, 346), (731, 346), (680, 400), (731, 400)], dtype=np.float32)
print("相机内参:")
print(mtx)
print("畸变系数:")
print(dist)
reval ,rvec, tvec =cv2.solvePnP( op, ip, mtx, dist)
distance = np.linalg.norm(tvec)
print(distance)
img=cv2.imread('1.jpg',1)
text = f'distance:{distance:.1f}mm'
cv2.putText(img,text,(20,80), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)
cv2.imshow("first",img)
cv2.waitKey(0)
cv2.imwrite("img1.jpg",img)