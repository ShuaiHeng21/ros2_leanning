import rclpy
from demo_python_pkg.person_node import PersonNode

class WriterNode(PersonNode):
    def __init__(self, name_value: str, age_value:int, node_name: str,book:str) -> None:
        super().__init__(name_value, age_value, node_name)
        self.book = book


def main():
    rclpy.init()
    writer = WriterNode("帅",18, "writer_node", "毛选")
    person_node = PersonNode("张三",18,"person_node")
    person_node.eat("鱼香肉丝")
    writer.eat("糖醋鱼")
    rclpy.spin(writer)
    rclpy.spin(person_node)
    rclpy.shutdown()