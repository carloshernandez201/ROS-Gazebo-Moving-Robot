from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from ament_index_python.packages import get_package_share_directory
import os
import xacro

def generate_launch_description():
    pkg_my_robot = get_package_share_directory('my_robot_sim')
    pkg_gazebo = get_package_share_directory('gazebo_ros')

    xacro_path = os.path.join(pkg_my_robot, 'urdf', 'my_robot.urdf.xacro')
    controller_config = os.path.join(pkg_my_robot, 'config', 'controllers.yaml')

    # Convert xacro to robot_description XML string
    doc = xacro.process_file(xacro_path)
    robot_description_config = doc.toxml()

    return LaunchDescription([
        # Launch Gazebo
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                os.path.join(pkg_gazebo, 'launch', 'gazebo.launch.py')
            )
        ),

        # Robot State Publisher
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            output='screen',
            parameters=[{
                'robot_description': robot_description_config
            }]
        ),

        # Spawn entity in Gazebo
        Node(
            package='gazebo_ros',
            executable='spawn_entity.py',
            arguments=[
                '-entity', 'my_robot',
                '-topic', 'robot_description'
            ],
            output='screen'
        ),

        # Launch controller manager
        Node(
            package='controller_manager',
            executable='ros2_control_node',
            parameters=[{
                'robot_description': robot_description_config
            }, controller_config],
            output='screen'
        ),

        # Load joint state broadcaster
        Node(
            package='controller_manager',
            executable='spawner',
            arguments=['joint_state_broadcaster'],
            output='screen'
        ),

        # Load diff drive controller
        Node(
            package='controller_manager',
            executable='spawner',
            arguments=['diff_drive_controller'],
            output='screen'
        ),
    ])
