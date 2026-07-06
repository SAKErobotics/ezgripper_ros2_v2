# EZGripper ROS2 Driver

ROS2 driver for SAKE Robotics EZGripper.

## Architecture

This driver depends on the **generic EZGripper DDS interface** for hardware communication:

- **Generic Interface**: https://github.com/SAKErobotics/ezgripper-dds-interface
- **This Repository**: ROS2 wrapper for generic interface
- **Purpose**: ROS2 integration with standard topics/actions

## Requirements

- EZGripper with Protocol 2.0 servos
- ROS2 Humble or newer
- Python 3.8+

**Need to upgrade servos?** See [Servo Upgrade Guide](SERVO_UPGRADE.md)

## Quick Start

### Installation

```bash
# 1. Install generic EZGripper DDS interface
pip install git+https://github.com/SAKErobotics/ezgripper-dds-interface.git

# 2. Clone into your ROS2 workspace
cd ~/ros2_ws/src
git clone https://github.com/SAKErobotics/ezgripper_ros2_v2.git

# 3. Install dependencies
rosdep install --from-paths src --ignore-src -r -y

# 4. Build
cd ~/ros2_ws
colcon build --symlink-install
source install/setup.bash
```

### Run Single Gripper

```bash
# Launch driver
ros2 launch ezgripper_ros2_v2 single_gripper.launch.py

# Control gripper (close)
ros2 action send_goal /ezgripper_left/gripper_cmd control_msgs/action/GripperCommand "{command: {position: 0.0, max_effort: 0.5}}"

# Control gripper (open)
ros2 action send_goal /ezgripper_left/gripper_cmd control_msgs/action/GripperCommand "{command: {position: 0.1, max_effort: 0.5}}"
```

### Multiple Grippers

```bash
# Terminal 1: Left gripper
ros2 launch ezgripper_ros2_v2 single_gripper.launch.py side:=left servo_id:=1

# Terminal 2: Center gripper
ros2 launch ezgripper_ros2_v2 single_gripper.launch.py side:=center servo_id:=2

# Terminal 3: Right gripper
ros2 launch ezgripper_ros2_v2 single_gripper.launch.py side:=right servo_id:=3
```

## Configuration

### Change Serial Port

```bash
ros2 launch ezgripper_ros2_v2 single_gripper.launch.py port:=/dev/ttyUSB1
```

### Change Servo ID

```bash
ros2 launch ezgripper_ros2_v2 single_gripper.launch.py servo_id:=2
```

### Change Gripper Name

```bash
ros2 launch ezgripper_ros2_v2 single_gripper.launch.py side:=right
```

## Troubleshooting

### Permission Denied

```bash
sudo adduser $USER dialout
# Then reboot
```

### Gripper Not Responding

```bash
# Check serial port
ls -la /dev/ttyUSB*

# Check diagnostics
ros2 topic echo /diagnostics

# Calibrate gripper
ros2 service call /ezgripper_left/calibrate std_srvs/Empty
```

## Topics & Actions

- **Action**: `/ezgripper_{side}/gripper_cmd` - Control gripper
- **Topic**: `/ezgripper_{side}/joint_states` - Current position
- **Service**: `/ezgripper_{side}/calibrate` - Calibrate gripper

## Advanced Documentation

- [Servo Upgrade Guide](SERVO_UPGRADE.md) - Upgrade servos to Protocol 2.0
- [Contributing](CONTRIBUTING.md) - Development guide
- [Changelog](CHANGELOG.md) - Version history

## Support

- [GitHub Issues](https://github.com/SAKErobotics/ezgripper_ros2_v2/issues)
- [SAKE Robotics](https://sakerobotics.com/)

## License

BSD License - See [LICENSE](LICENSE) file
