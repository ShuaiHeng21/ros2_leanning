#include "rclcpp/rclcpp.hpp"

class PersonNode: public rclcpp::Node
{
    private:
        std::string name;
        int age;
    public:
        PersonNode(const std::string& name_value, const int& age, const std::string& node_name):Node(node_name)
        {
            this->name = name_value;
            this->age = age;
        };

        void eat(const std::string& food_value)
        {
            // food_value = "鱼香肉丝";
            // std::cout << food_value << std::endl;
            RCLCPP_INFO(this->get_logger(), "我是%s, %d, 爱吃%s", this->name.c_str(), this->age, food_value.c_str());
        };

};

int main(int argc, const char** argv)
{
    rclcpp::init(argc, argv);
    auto node = std::make_shared<PersonNode>("张三",25, "zhangsan_node");
    // auto node = std::make_shared<PersonNode>("zhangsan_node");

    RCLCPP_INFO(node->get_logger(), "你好，c++节点");
    node->eat("鱼香肉丝");
    rclcpp::spin(node);
    rclcpp::shutdown();
    return 0;
}


