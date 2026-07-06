# Changelog

All notable changes to the EZGripper ROS2 V2 driver will be documented in this file.

## [2.0.0] - 2024-07-05

### Added
- Modern ROS2 driver based on Protocol 2.0 hardware communication
- Standard ROS2 interfaces (topics, actions, services)
- Multi-gripper support via independent single gripper instances
- Improved diagnostics and error reporting
- Simplified installation with minimal dependencies
- Comprehensive migration guide from V1
- Single gripper launch file with configurable side and servo ID
- Hardware calibration service
- Joint state publishing at configurable rates

### Changed
- Hardware communication upgraded from Protocol 1.0 to Protocol 2.0
- Default baudrate increased to 1 Mbps (from 57600)
- Topic naming simplified (e.g., `/ezgripper_left/gripper_cmd`)
- Configuration unified into single YAML file
- Dependency on Dynamixel SDK >= 4.0.0
- Removed external DDS dependencies (uses ROS2's native DDS)

### Removed
- Old Protocol 1.0 hardware layer
- Custom DDS configuration requirements
- Multiple configuration files per gripper
- External unitree-sdk2py dependency

### Fixed
- Improved hardware reliability with Protocol 2.0
- Better error handling and recovery
- Cleaner ROS2 integration
- Simplified startup and dependency management

### Security
- No security changes in this release

## [1.0.0] - Previous Version

### Legacy Features
- Protocol 1.0 hardware communication
- Custom libezgripper implementation
- Multiple configuration approach
- External DDS dependencies for some configurations

*Note: Version 1.0 is now deprecated. Users should migrate to version 2.0.*
