import rclpy
from rclpy.node import Node
import requests
import threading

class NovelPubNode(Node):
    def __init__(self, node_name):
        super().__init__(node_name)
        self.get_logger().info(f"{node_name}, 启动")

    def download(self, url):
        response = requests.get(url)
        response.encoding = 'utf-8'
        text = response.text
        self.get_logger().info(f"下载{url},{len(text)} 启动")



def main():
    rclpy.init()
    node = NovelPubNode("novel_pub")
    node.download('http://0.0.0.0:8000/novel1.txt')
    node.download('http://0.0.0.0:8000/novel2.txt')
    node.download('http://0.0.0.0:8000/novel3.txt')
    rclpy.spin(node)
    rclpy.shutdown()
