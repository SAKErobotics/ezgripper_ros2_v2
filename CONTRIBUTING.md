# Contributing

Quick guide for contributing to EZGripper ROS2 V2.

## Development Setup

```bash
# Clone repository
cd ~/ros2_ws/src
git clone https://github.com/SAKErobotics/ezgripper_ros2_v2.git

# Install dependencies
rosdep install --from-paths src --ignore-src -r -y
pip install dynamixel-sdk>=4.0.0

# Build
cd ~/ros2_ws
colcon build --symlink-install --packages-select ezgripper_ros2_v2
source install/setup.bash
```

## Testing

```bash
# Launch driver
ros2 launch ezgripper_ros2_v2 single_gripper.launch.py

# Test action
ros2 action send_goal /ezgripper_left/gripper_cmd control_msgs/action/GripperCommand "{command: {position: 0.0, max_effort: 0.5}}"

# Check diagnostics
ros2 topic echo /diagnostics
```

## Pull Requests

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## Issues

When reporting issues, include:
- ROS2 version
- Python version
- Hardware setup
- Steps to reproduce
- Error messages

## License

Contributions are licensed under BSD 3-Clause.
