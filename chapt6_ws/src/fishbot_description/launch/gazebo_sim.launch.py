import launch
import launch.event_handlers
import launch.launch_description_sources
import launch_ros
from ament_index_python.packages import get_package_share_directory
import os

import launch_ros.parameter_descriptions

def generate_launch_description():
    # 获取默认的urdf路径
    urdf_package_path = get_package_share_directory("fishbot_description")
    default_xacro_path = os.path.join(urdf_package_path, 'urdf', 'first_robot.urdf.xacro')
    default_gazebo_world_path = os.path.join(urdf_package_path, 'world', 'custom_room.world')
    # default_rviz_config = os.path.join(urdf_package_path, 'config', 'display_robotmodel.rviz')
    # 声明一个urdf目录的参数，方便修改
    action_declare_arg_mode_path = launch.actions.DeclareLaunchArgument(name='model', 
                            default_value=str(default_xacro_path), description="加载的模型文件路径")
    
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

    # launch gazebo
    action_launch_gazebo = launch.actions.IncludeLaunchDescription(
        launch.launch_description_sources.PythonLaunchDescriptionSource(
            [get_package_share_directory('gazebo_ros'),'/launch','/gazebo.launch.py']
        ),
        launch_arguments=[('world', default_gazebo_world_path),('verbose','true')]
    )

    action_spawn_entity = launch_ros.actions.Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=['-topic', '/robot_description', '-entity', "fishrobot"]

    )

    action_load_joint_state_controller = launch.actions.ExecuteProcess(
        cmd='ros2 control load_controller fishbot_joint_state_broadcaster --set-state active'.split(' '),
        output='screen'
    )

    # action_load_effort_controller = launch.actions.ExecuteProcess(
    #     cmd='ros2 control load_controller fishbot_effort_controller --set-state active'.split(' '),
    #     output='screen'
    # )

    action_load_diff_driver_controller = launch.actions.ExecuteProcess(
        cmd='ros2 control load_controller fishbot_diff_drive_controller --set-state active'.split(' '),
        output='screen'
    )


    return launch.LaunchDescription([
        action_declare_arg_mode_path,
        print_model_action,
        action_robot_state_publisher,
        action_launch_gazebo,
        action_spawn_entity,
        launch.actions.RegisterEventHandler(
            event_handler=launch.event_handlers.OnProcessExit(
                target_action=action_spawn_entity,
                on_exit=[action_load_joint_state_controller]
            )
        ),
        launch.actions.RegisterEventHandler(
            event_handler=launch.event_handlers.OnProcessExit(
                target_action=action_load_joint_state_controller,
                on_exit=[action_load_diff_driver_controller]
            )
        )
    ])