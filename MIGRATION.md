# Migration Guide from EZGripper ROS2 V1 to V2

This guide helps you migrate from the previous EZGripper ROS2 driver to the modern V2 driver.

## Key Changes

### 1. Package Name
- **Old**: `ezgripper_ros2` (or `ezgripper_driver`)
- **New**: `ezgripper_ros2_v2`

### 2. Hardware Communication
- **Old**: Protocol 1.0 (older Dynamixel communication)
- **New**: Protocol 2.0 (modern Dynamixel SDK with improved reliability)

### 3. Dependencies
- **Old**: Custom libezgripper with Protocol 1.0
- **New**: Dynamixel SDK >= 4.0.0 with Protocol 2.0

### 4. Configuration
- **Old**: Multiple configuration files per gripper
- **New**: Unified YAML configuration

## Migration Steps

### Step 1: Update Dependencies

Remove old dependencies and install new ones:

```bash
# Remove old package
cd ~/ros2_ws/src
rm -rf ezgripper_ros2  # or old package name

# Install new package
git clone https://github.com/SAKErobotics/ezgripper_ros2_v2.git

# Install dependencies
rosdep install --from-paths src --ignore-src -r -y
pip install dynamixel-sdk>=4.0.0
```

### Step 2: Update Launch Files

**Old launch file:**
```python
# Old approach
Node(
    package='ezgripper_ros2',
    executable='ezgripper_action_server',
    parameters=[{
        'port': '/dev/ttyUSB0',
        'baudrate': 57600,
        'gripper_1.action_name': 'gripper_cmd',
        'gripper_1.servo_ids': [1],
        'gripper_1.robot_ns': 'main',
    }]
)
```

**New launch file:**
```python
# New approach
Node(
    package='ezgripper_ros2_v2',
    executable='ezgripper_driver',
    parameters=[{
        'port': '/dev/ttyUSB0',
        'baudrate': 1000000,  # Note: higher baudrate for Protocol 2.0
        'side': 'left',
        'servo_ids': [1],
    }]
)
```

### Step 3: Update Topic Names

**Old topics:**
- `/main/ezgripper_controller/gripper_cmd` (action)
- `/main/joint_states` (topic)

**New topics:**
- `/ezgripper_left/gripper_cmd` (action)
- `/ezgripper_left/joint_states` (topic)

### Step 4: Update MoveIt Configuration

If using MoveIt, update your ros2_control configuration:

**Old:**
```xml
<ros2_control name="EZGripperInterface">
  <hardware>
    <plugin>ezgripper_hardware/EZGripperHardwareInterface</plugin>
  </hardware>
  <joint name="left_ezgripper_knuckle_palm_L1_1">
    <command_interface name="position">
      <param name="min">-1.5707</param>
      <param name="max">0.27</param>
    </command_interface>
  </joint>
</ros2_control>
```

**New:**
```xml
<ros2_control name="EZGripperInterface">
  <hardware>
    <plugin>ezgripper_ros2_v2/EZGripperHardwareInterface</plugin>
  </hardware>
  <joint name="left_ezgripper_finger_joint">
    <command_interface name="position">
      <param name="min">0.0</param>
      <param name="max">0.1</param>
    </command_interface>
  </joint>
</ros2_control>
```

### Step 5: Update Baudrate

Protocol 2.0 uses higher baudrate by default:

**Old**: 57600 baud
**New**: 1000000 baud (1 Mbps)

Update your serial port configuration accordingly.

### Step 6: Test the Migration

```bash
# Build the new package
cd ~/ros2_ws
colcon build --symlink-install
source install/setup.bash

# Launch the driver
ros2 launch ezgripper_ros2_v2 single_gripper.launch.py

# Test with action client
ros2 action send_goal /ezgripper_left/gripper_cmd control_msgs/action/GripperCommand "{command: {position: 0.0, max_effort: 0.5}}"

# Check joint states
ros2 topic echo /ezgripper_left/joint_states

# Check diagnostics
ros2 topic echo /diagnostics
```

### Step 7: Multiple Gripper Setup (If Applicable)

For multiple grippers, launch independent instances instead of using a single multi-gripper driver:

**Old approach (single driver for multiple grippers):**
```bash
ros2 launch ezgripper_ros2 triple_gripper.launch.py
```

**New approach (independent instances):**
```bash
# Terminal 1: Left gripper
ros2 launch ezgripper_ros2_v2 single_gripper.launch.py side:=left servo_id:=1

# Terminal 2: Center gripper
ros2 launch ezgripper_ros2_v2 single_gripper.launch.py side:=center servo_id:=2

# Terminal 3: Right gripper
ros2 launch ezgripper_ros2_v2 single_gripper.launch.py side:=right servo_id:=3
```

This approach provides:
- Better isolation and fault tolerance
- Independent gripper control
- Flexible configuration per gripper
- Easier debugging and maintenance

## Compatibility Notes

### Hardware Compatibility
- V2 driver requires Dynamixel servos that support Protocol 2.0
- Most modern EZGripper units are compatible
- Contact SAKE Robotics if unsure about your hardware

### Software Compatibility
- V2 driver is compatible with ROS2 Humble and newer
- Python 3.8+ required
- Dynamixel SDK 4.0.0+ required

### Breaking Changes
- Topic names have changed (simplified structure)
- Action interface remains compatible (control_msgs/GripperCommand)
- Joint names may need updating in URDF files
- Baudrate default changed to 1 Mbps
- Multi-gripper setup now uses independent instances instead of single driver

## Rollback Plan

If you need to rollback to V1:

```bash
cd ~/ros2_ws/src
rm -rf ezgripper_ros2_v2
git clone https://github.com/SAKErobotics/EZGripper_ros2.git  # Old version
rosdep install --from-paths src --ignore-src -r -y
colcon build --symlink-install
```

## Support

For migration issues:
- GitHub Issues: https://github.com/SAKErobotics/ezgripper_ros2_v2/issues
- SAKE Robotics: https://sakerobotics.com/
