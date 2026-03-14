import rclpy
from rclpy.node import Node
from tf2_ros import TransformListener, Buffer # 坐标监听器
from geometry_msgs.msg import TransformStamped # 消息接口
from tf_transformations import quaternion_from_euler, euler_from_quaternion # 欧拉角转四元数 
import math # 角度转弧度

class TFBroadcaster(Node):
    def __init__(self):
        super().__init__('tf_broadcaster')
        self.buffer_ = Buffer()
        self.listener_ = TransformListener(self.buffer_, self)
        # self.publish_tf()
        self.timer = self.create_timer(0.01, self.get_transform)

    def get_transform(self):
        """
        实时查询坐标关系
        """
        try:
            result = self.buffer_.lookup_transform('base_link', 'bottle_link', 
                                                   rclpy.time.Time(seconds=0), rclpy.time.Duration(seconds=1.0) )
            transform = result.transform
            self.get_logger().info(f"平移:{transform.translation},  旋转: {transform.rotation}")
            ori_rpy = euler_from_quaternion(
                [transform.rotation.x,
                transform.rotation.y,
                transform.rotation.z,
                transform.rotation.w]
                )
            self.get_logger().info(f"旋转RPY:{ori_rpy}")
        except Exception as e:
            self.get_logger().warn(f"exception:{str(e)}")


def main():
    rclpy.init()
    node = TFBroadcaster()
    rclpy.spin(node)
    rclpy.shutdown()



