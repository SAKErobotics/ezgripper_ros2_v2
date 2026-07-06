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
    
    side_arg = DeclareLaunchArgument(
        'side',
        default_value='left',
        description='Gripper side identifier'
    )
    
    servo_id_arg = DeclareLaunchArgument(
        'servo_id',
        default_value='1',
        description='Servo ID for single gripper'
    )
    
    # Create driver node
    driver_node = Node(
        package='ezgripper_ros2_v2',
        executable='ezgripper_driver',
        parameters=[{
            'port': LaunchConfiguration('port'),
            'side': LaunchConfiguration('side'),
            'servo_ids': [int(LaunchConfiguration('servo_id').perform(None))],
            'update_rate': 50.0,
        }],
        output='screen',
        emulate_tty=True,
    )
    
    return LaunchDescription([
        port_arg,
        side_arg,
        servo_id_arg,
        driver_node,
    ])
