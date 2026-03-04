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

from rcl_interfaces.srv import SetParameters
from rcl_interfaces.msg import Parameter, ParameterValue, ParameterType


class FaceDetectClientNode(Node):
    def __init__(self):
        super().__init__("Face_Detect_CLIENT_Node")
        self.bridge = CvBridge()
        self.client = self.create_client(FaceDetector, "face_detect")
        self.get_logger().info("Face_Detect_Client_Node startup")
        self.default_image_path = os.path.join(get_package_share_directory('demo_python_service') , 'resource/test3.jpg')
        self.image = cv2.imread(self.default_image_path)

    def call_set_parameters(self, parameters):
        """
        调用服务，修改参数值
        """
        # 1. 创建一个客户端
        update_param = self.create_client(SetParameters,"/Face_Detect_Node/set_parameters")
        while update_param.wait_for_service(timeout_sec=1.0) is False:
            self.get_logger().info("waiting parameter service active")
        # 2. 创建request
        request = SetParameters.Request()
        request.parameters = parameters
        # 3. 调用服务端更新参数
        future = update_param.call_async(request)
        rclpy.spin_until_future_complete(self,future) # 等待服务端返回响应
        response = future.result()
        return response
    
    def update_detect_mode(self, model="hog"):
        """
        根据传入的model，构造parameters，然后调用call_set_parameters更新服务端的参数
        """
        # 1. 创建参数对象
        param = Parameter()
        param.name= "model"
        # 2. 赋值
        param_value = ParameterValue()
        param_value.string_value = model
        param_value.type = ParameterType.PARAMETER_STRING
        param.value = param_value
        # 3.  请求更新参数
        response = self.call_set_parameters([param])
        for result in response.results:
            self.get_logger().info(f"设置参数结果{result.successful} && {result.reason}")

    def send_request(self):
        while self.client.wait_for_service(timeout_sec=1.0) is False:
            self.get_logger().info("waiting service")

        # 2.构造request
        request = FaceDetector.Request()
        request.image = self.bridge.cv2_to_imgmsg(self.image)
        # 3.发送请求并等待处理完成
        future = self.client.call_async(request) # 现在的future并没有包含响应结果，需要等待服务端处理完成才会把结果放到future中
        # while future.done():
        #     time.sleep(1.0) # 休眠当前进程，等待服务处理完成, 会造成当前线程无法接收来自服务端的返回，会死循环

        rclpy.spin_until_future_complete(self,future) # 等待服务端返回响应
        response = future.result()
        self.get_logger().info(f"获取响应，共检测到{response.number}个人脸，耗时{response.use_time}s")
        # self.show_response(response)



    def show_response(self, response):
        for i in range(response.number):
            top = response.top[i]
            right = response.right[i]
            left = response.left[i]
            bottom = response.bottom[i]
            # 绘制人脸边框
            cv2.rectangle(self.image, (left, top), (right, bottom), (255, 0, 0), 4)
        cv2.imshow('Face Detect Result', self.image)
        cv2.waitKey(0)  # 也是阻塞的，会导致spin无法正常运行

 
def main():
    rclpy.init()
    node = FaceDetectClientNode()
    node.update_detect_mode("hog")
    node.send_request()
    node.update_detect_mode("cnn")
    node.send_request()
    rclpy.spin(node)
    rclpy.shutdown()

