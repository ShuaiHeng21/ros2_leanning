import face_recognition
import cv2
# 获取功能包share目录绝对路径
from ament_index_python.packages import get_package_share_directory
import os

def main():
    # 获取图片的真实路径
    default_image_path = os.path.join(get_package_share_directory('demo_python_service') , 'resourse/face.jpg')
    print("图片路径:", default_image_path)
    # 使用cv2加载图片
    image_bgr = cv2.imread(default_image_path)
        
    # 检测人脸

    # image_rgb = cv2.cvtColor(image_bgr)
    face_locations = face_recognition.face_locations(image_bgr,number_of_times_to_upsample=1,model='hog')
    print("location: ",face_locations)
    # 绘制人脸边框
    for top, right , bottom, left in face_locations:
        cv2.rectangle(image_bgr, (left, top), (right, bottom), (255, 0, 0), 4)
    # 结果显示
    cv2.imshow('Face Detect Result', image_bgr)
    cv2.waitKey(0)

