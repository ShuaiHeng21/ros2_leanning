import launch
import launch_ros
from ament_index_python.packages import get_package_share_directory
import os

import launch_ros.parameter_descriptions

def generate_launch_description():
    # 获取默认的urdf路径
    urdf_package_path = get_package_share_directory("fishbot_description")
    default_urdf_path = os.path.join(urdf_package_path, 'urdf', 'first_bot.urdf')
    default_rviz_config = os.path.join(urdf_package_path, 'config', 'display_robotmodel.rviz')
    # 声明一个urdf目录的参数，方便修改
    action_declare_arg_mode_path = launch.actions.DeclareLaunchArgument(name='model', 
                            default_value=str(default_urdf_path), description="加载的模型文件路径")
    
    model_path = launch.substitutions.LaunchConfiguration('model')
    # 通过文件路径，获取内容，并转换成参数值对象，以供传入 robot_state_publisher
    # command_result = launch.substitutions.Command(['cat ', launch.substitutions.LaunchConfiguration('model')])
    command_result = launch.substitutions.Command(['xacro ', model_path])
    
    print_model_action = launch.actions.LogInfo(
            msg=["模型路径: ", model_path]
    )    
    robot_description_value = launch_ros.parameter_descriptions.ParameterValue(command_result, value_type=str)
    # 关键修改：让 robot_state_publisher 发布 robot_description
    action_robot_state_publisher = launch_ros.actions.Node(
        package="robot_state_publisher", 
        executable="robot_state_publisher",
        parameters=[{
            'robot_description': robot_description_value,
            'publish_frequency': 50.0,  # 可选
            'ignore_timestamp': False,  # 可选
        }],
        output='screen'
    )

    # 使用 joint_state_publisher_gui
    action_joint_state_publisher = launch_ros.actions.Node(
        package="joint_state_publisher_gui",  # 改为 GUI 版本
        executable="joint_state_publisher_gui",
        output='screen'
    )
    action_rviz_node = launch_ros.actions.Node(
        package='rviz2',
        executable='rviz2',
        arguments=['-d', default_rviz_config],
        output='screen'  # 添加输出
    )


    return launch.LaunchDescription([
        action_declare_arg_mode_path,
        print_model_action,
        action_robot_state_publisher,
        action_joint_state_publisher,
        action_rviz_node,
    ])