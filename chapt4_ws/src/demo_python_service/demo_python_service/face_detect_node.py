import rclpy
from rclpy.node import Node
from chapt4_interfaces.srv import FaceDetector
import face_recognition
import cv2
# 获取功能包share目录绝对路径
from ament_index_python.packages import get_package_share_directory
import os

from cv_bridge import CvBridge
import time
from rcl_interfaces.msg import SetParametersResult
import rclpy.parameter

class FaceDetectNode(Node):
    def __init__(self):
        super().__init__("Face_Detect_Node")
        self.services_ = self.create_service(FaceDetector, "face_detect", self.detect_face_callback )
        self.bridge = CvBridge()
        self.declare_parameter("number_of_times_to_upsample",1)
        self.declare_parameter("model","hog")
        self.number_of_times_to_upsample=self.get_parameter("number_of_times_to_upsample").value
        self.model=self.get_parameter("model").value
        self.get_logger().info("Face_Detect_Node startup")
        self.add_on_set_parameters_callback(self.parameters_callback)
        # self.set_parameters([rclpy.Parameter("model", rclpy.Parameter.Type.STRING), "cnn"]) # 设置自身节点的参数

    def parameters_callback(self, parameters):
        for parameter in parameters:
            self.get_logger().info(f"{parameter.name}->{parameter.value}")
            if parameter.name == "number_of_times_to_upsample":
                self.number_of_times_to_upsample = parameter.value
            if parameter.name == "model":
                self.model = parameter.value
        
        return SetParametersResult(successful=True)


    def detect_face_callback(self, request, response):
        if request.image.data:
            cv_image = self.bridge.imgmsg_to_cv2(request.image)
        else:
            self.default_image_path = os.path.join(get_package_share_directory('demo_python_service') , 'resourse/face.jpg')
            print("图片路径:", self.default_image_path)
            # 使用cv2加载图片
            cv_image = cv2.imread(self.default_image_path)
            self.get_logger().info(f"request为空，使用默认图像！")

        # cv_image 已经是一个OpenCV格式的图像了
        start_time = time.time()
        self.get_logger().info(f"加载完成图像，开始识别")

        # 检测人脸

        # image_rgb = cv2.cvtColor(image_bgr)
        face_locations = face_recognition.face_locations(cv_image,
                    number_of_times_to_upsample=self.number_of_times_to_upsample,
                    model=self.model)
        print("location: ",face_locations)
        response.use_time = time.time() - start_time
        response.number = len(face_locations)
        for top, right , bottom, left in face_locations:
            response.top.append(top)
            response.right.append(right)
            response.bottom.append(bottom)
            response.left.append(left)

            # cv2.rectangle(cv_image, (left, top), (right, bottom), (255, 0, 0), 4)

        return response # 必须返回response

 
def main():
    rclpy.init()
    node = FaceDetectNode()
    rclpy.spin(node)
    rclpy.shutdown()

