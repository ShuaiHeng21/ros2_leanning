import rclpy
from rclpy.node import Node

class PersonNode(Node):
    def __init__(self, name_value:str,
                 age_value:int,
                 node_name:str ) -> None:
        super().__init__(node_name)
        self.name = name_value
        self.age = age_value

    def eat(self, food_name:str):
        """

        """
        # print(f"{self.name}.{self.age}岁,爱吃{food_name}")
        self.get_logger().info(f"{self.name}.{self.age}岁,爱吃{food_name}")

def main():
    rclpy.init()

    node = PersonNode("张三",18,"person_node")
    node.get_logger
    node.eat("鱼香肉丝")

    rclpy.spin(node)
    rclpy.shutdown()

