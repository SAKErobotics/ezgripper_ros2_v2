# Contributing to EZGripper ROS2 V2

Thank you for your interest in contributing to the EZGripper ROS2 V2 driver!

## Development Setup

### Prerequisites
- ROS2 Humble (or newer)
- Python 3.8+
- Dynamixel SDK >= 4.0.0

### Setup Development Environment

```bash
# Clone the repository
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

## Code Style

### Python
- Follow PEP 8 guidelines
- Use 4 spaces for indentation
- Maximum line length: 100 characters
- Use type hints where appropriate

### ROS2
- Follow ROS2 Python coding conventions
- Use ROS2 logging instead of print statements
- Proper error handling with try/except blocks
- Thread-safe operations where needed

## Testing

### Unit Tests
```bash
cd ~/ros2_ws
colcon test --packages-select ezgripper_ros2_v2
```

### Integration Tests
```bash
# Launch driver in simulation mode
ros2 launch ezgripper_ros2_v2 single_gripper.launch.py port:=/dev/ttyUSB0

# Test action interface
ros2 action send_goal /ezgripper_left/gripper_cmd control_msgs/action/GripperCommand "{command: {position: 0.0, max_effort: 0.5}}"

# Check diagnostics
ros2 topic echo /diagnostics
```

## Pull Request Process

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Add tests if applicable
5. Ensure all tests pass
6. Commit your changes (`git commit -m 'Add amazing feature'`)
7. Push to the branch (`git push origin feature/amazing-feature`)
8. Open a Pull Request

### Pull Request Guidelines
- Clear description of changes
- Reference related issues
- Update documentation if needed
- Ensure CI/CD checks pass
- Request review from maintainers

## Issue Reporting

When reporting issues, please include:
- ROS2 distribution and version
- Python version
- Hardware configuration
- Steps to reproduce
- Expected vs actual behavior
- Relevant logs and error messages

## License

By contributing, you agree that your contributions will be licensed under the BSD 3-Clause License.

## Contact

For questions:
- GitHub Issues: https://github.com/SAKErobotics/ezgripper_ros2_v2/issues
- SAKE Robotics: https://sakerobotics.com/
