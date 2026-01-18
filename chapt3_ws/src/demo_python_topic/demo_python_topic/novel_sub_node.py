import espeakng
import rclpy
from rclpy.node import Node
import requests
import threading
from example_interfaces.msg import String
from queue import Queue # 多线程有同步问题，使用队列可以解决
import time


class NovelSubNode(Node):
    def __init__(self, node_name):
        super().__init__(node_name)
        self.get_logger().info(f"{node_name}, 启动")
        self.novels_queue_ = Queue()
        self.novel_subscriber_ = self.create_subscription(String, "novel", self.novel_callback, 10)
        self.speech_thread_ = threading.Thread(target=self.speake_thread)
        self.speech_thread_.start()

    def novel_callback(self, msg):
        self.novels_queue_.put(msg.data)


    def speake_thread(self):
        speaker = espeakng.Speaker()
        speaker.voice = 'zh'

        while rclpy.ok(): # 检测当前ROS上下文是否ok,其实就是这个node还存在，对应shutdown
            if self.novels_queue_.qsize() >0:
                text = self.novels_queue_.get()
                self.get_logger().info(f"朗读{text}")
                speaker.say(text)
                speaker.wait()
            else:
                # 休眠当前线程
                time.sleep(1)

def main():
    rclpy.init()
    node = NovelSubNode("novel_sub")
    rclpy.spin(node)
    rclpy.shutdown()
