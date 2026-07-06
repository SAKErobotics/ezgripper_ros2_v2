# Migration from V1 to V2

Quick guide to upgrade from the old EZGripper ROS2 driver.

## Quick Migration

```bash
# Remove old driver
cd ~/ros2_ws/src
rm -rf ezgripper_ros2

# Install new driver
git clone https://github.com/SAKErobotics/ezgripper_ros2_v2.git

# Install dependencies
rosdep install --from-paths src --ignore-src -r -y
pip install dynamixel-sdk>=4.0.0

# Build
cd ~/ros2_ws
colcon build --symlink-install
source install/setup.bash
```

## Key Changes

### Launch Command

**Old:**
```bash
ros2 launch ezgripper_ros2 joy.launch.py
```

**New:**
```bash
ros2 launch ezgripper_ros2_v2 single_gripper.launch.py
```

### Topic Names

**Old:** `/main/ezgripper_controller/gripper_cmd`  
**New:** `/ezgripper_left/gripper_cmd`

### Baudrate

**Old:** 57600  
**New:** 1000000 (1 Mbps)

## Multiple Grippers

**Old:** Single driver for all grippers  
**New:** Independent instances (more robust)

```bash
# Launch each gripper separately
ros2 launch ezgripper_ros2_v2 single_gripper.launch.py side:=left servo_id:=1
ros2 launch ezgripper_ros2_v2 single_gripper.launch.py side:=center servo_id:=2
ros2 launch ezgripper_ros2_v2 single_gripper.launch.py side:=right servo_id:=3
```

## Test

```bash
# Launch driver
ros2 launch ezgripper_ros2_v2 single_gripper.launch.py

# Test control
ros2 action send_goal /ezgripper_left/gripper_cmd control_msgs/action/GripperCommand "{command: {position: 0.0, max_effort: 0.5}}"
```

## Need Help?

- [GitHub Issues](https://github.com/SAKErobotics/ezgripper_ros2_v2/issues)
- [SAKE Robotics](https://sakerobotics.com/)
