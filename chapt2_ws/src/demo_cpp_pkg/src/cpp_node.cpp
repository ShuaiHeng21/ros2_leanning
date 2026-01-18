
#include <iostream>
#include "rclcpp/rclcpp.hpp"


int main(int argc, char** argv)
{

    rclcpp::init(argc, argv);
    auto node = std::make_shared<rclcpp::Node>("cpp_node");
    RCLCPP_INFO(node->get_logger(), "你好，c++节点");
    rclcpp::spin(node);
    rclcpp::shutdown();
    // std::cout << "程序数量=" << argc << std::endl;
    // std::cout << "程序内容=" << argv[1] << std::endl;
    // std::string arg1 = argv[1];
    // if (arg1 == "--help")
    // {
    //     std::cout << "现在没有help功能" << std::endl;

    // }
    return 0;
}