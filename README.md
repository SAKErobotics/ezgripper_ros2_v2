# EZGripper ROS2 Driver V2

Modern ROS2 driver for SAKE Robotics EZGripper with improved hardware communication and cleaner ROS2 integration.

## Features

- **Modern Hardware Interface**: Updated Dynamixel communication for better reliability
- **Standard ROS2 Integration**: Native ROS2 topics, actions, and services
- **Multi-Gripper Support**: Single, dual, and triple gripper configurations
- **ROS2 Control Integration**: Compatible with ros2_control and MoveIt
- **Improved Diagnostics**: Enhanced hardware monitoring and error reporting
- **Simplified Installation**: Standard ROS2 package with minimal dependencies

## Installation

### Prerequisites

- ROS2 Humble (or newer)
- Python 3.8+
- EZGripper hardware connected via USB

### Install Dependencies

```bash
# Install ROS2 dependencies
rosdep install --from-paths src --ignore-src -r -y

# Install Python dependencies
pip install dynamixel-sdk>=4.0.0
```

### Build

```bash
cd ~/ros2_ws
colcon build --symlink-install
source install/setup.bash
```

## Quick Start

### Single Gripper

```bash
# Launch single gripper driver
ros2 launch ezgripper_ros2_v2 single_gripper.launch.py

# Control the gripper
ros2 action send_goal /ezgripper/gripper_cmd control_msgs/action/GripperCommand "{command: {position: 0.0, max_effort: 0.5}}"
```

### Triple Gripper

```bash
# Launch triple gripper driver
ros2 launch ezgripper_ros2_v2 triple_gripper.launch.py

# Control individual grippers
ros2 action send_goal /ezgripper_left/gripper_cmd control_msgs/action/GripperCommand "{command: {position: 0.0, max_effort: 0.5}}"
ros2 action send_goal /ezgripper_center/gripper_cmd control_msgs/action/GripperCommand "{command: {position: 0.0, max_effort: 0.5}}"
ros2 action send_goal /ezgripper_right/gripper_cmd control_msgs/action/GripperCommand "{command: {position: 0.0, max_effort: 0.5}}"
```

## Configuration

### Serial Port Configuration

Edit the config file to match your hardware:

```yaml
ezgripper_driver:
  ros__parameters:
    port: "/dev/ttyUSB0"
    baudrate: 1000000
    servo_ids: [1]  # Single gripper with servo ID 1
```

### Multi-Gripper Configuration

For triple gripper setups:

```yaml
ezgripper_driver:
  ros__parameters:
    grippers:
      left:
        servo_ids: [1]
      center:
        servo_ids: [2]
      right:
        servo_ids: [3]
```

## ROS2 Interface

### Topics

- `/ezgripper_{side}/joint_states` (sensor_msgs/JointState) - Current gripper positions
- `/diagnostics` (diagnostic_msgs/DiagnosticArray) - Hardware status and errors

### Actions

- `/ezgripper_{side}/gripper_cmd` (control_msgs/GripperCommand) - Gripper control

### Services

- `/ezgripper_{side}/calibrate` (std_srvs/Empty) - Calibrate gripper zero position

## Integration with MoveIt

This driver is compatible with MoveIt and ros2_control. See the integration guide for detailed setup instructions.

## Migration from V1

If you're migrating from the previous EZGripper ROS2 driver:

1. Update your package dependencies to `ezgripper_ros2_v2`
2. Update launch files to use the new package name
3. Update configuration files to match the new parameter structure
4. Test with your existing MoveIt configurations

See the migration guide for detailed instructions.

## Troubleshooting

### Serial Port Permissions

If you get permission denied errors:

```bash
sudo adduser $USER dialout
# Then reboot
```

### Gripper Not Responding

1. Check serial port: `ls -la /dev/ttyUSB*`
2. Verify servo IDs match your hardware
3. Check diagnostics: `ros2 topic echo /diagnostics`
4. Try calibration: `ros2 service call /ezgripper/calibrate std_srvs/Empty`

## License

BSD License - See LICENSE file for details

## Support

For issues and questions:
- GitHub Issues: https://github.com/SAKErobotics/ezgripper_ros2_v2/issues
- SAKE Robotics: https://sakerobotics.com/

## Acknowledgments

This driver incorporates improvements from the SAKE Robotics unitree-dex1-ezgripper-driver project.
