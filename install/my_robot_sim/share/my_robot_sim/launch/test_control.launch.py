from launch import LaunchDescription
from launch_ros.actions import Node
import os
import xacro
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    pkg = get_package_share_directory('my_robot_sim')
    xacro_path = os.path.join(pkg, 'urdf', 'my_robot.urdf.xacro')
    config_path = os.path.join(pkg, 'config', 'controllers.yaml')

    robot_description = xacro.process_file(xacro_path).toxml()

    return LaunchDescription([
        Node(
            package='controller_manager',
            executable='ros2_control_node',
            output='screen',
            parameters=[
                {'robot_description': robot_description},
                config_path
            ]
        )
    ])
