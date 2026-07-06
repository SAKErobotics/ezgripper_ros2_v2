from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration


def generate_launch_description():
    # Declare launch arguments
    port_arg = DeclareLaunchArgument(
        'port',
        default_value='/dev/ttyUSB0',
        description='Serial port for gripper communication'
    )
    
    # Create three driver nodes for triple gripper
    left_gripper = Node(
        package='ezgripper_ros2_v2',
        executable='ezgripper_driver',
        namespace='left',
        parameters=[{
            'port': LaunchConfiguration('port'),
            'side': 'left',
            'servo_ids': [1],
            'update_rate': 50.0,
        }],
        output='screen',
        emulate_tty=True,
    )
    
    center_gripper = Node(
        package='ezgripper_ros2_v2',
        executable='ezgripper_driver',
        namespace='center',
        parameters=[{
            'port': LaunchConfiguration('port'),
            'side': 'center',
            'servo_ids': [2],
            'update_rate': 50.0,
        }],
        output='screen',
        emulate_tty=True,
    )
    
    right_gripper = Node(
        package='ezgripper_ros2_v2',
        executable='ezgripper_driver',
        namespace='right',
        parameters=[{
            'port': LaunchConfiguration('port'),
            'side': 'right',
            'servo_ids': [3],
            'update_rate': 50.0,
        }],
        output='screen',
        emulate_tty=True,
    )
    
    return LaunchDescription([
        port_arg,
        left_gripper,
        center_gripper,
        right_gripper,
    ])
