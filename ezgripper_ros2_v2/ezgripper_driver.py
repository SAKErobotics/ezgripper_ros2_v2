#!/usr/bin/env python3
"""
EZGripper ROS2 V2 Driver

Modern ROS2 driver using Protocol 2.0 hardware layer.
Standard ROS2 interfaces with no external DDS dependencies.
"""

import rclpy
from rclpy.node import Node
from rclpy.action import ActionServer, GoalResponse, CancelResponse
from rclpy.executors import MultiThreadedExecutor
from control_msgs.action import GripperCommand
from sensor_msgs.msg import JointState
from diagnostic_msgs.msg import DiagnosticArray, DiagnosticStatus, KeyValue
from std_srvs.srv import Empty
import threading
import time
import sys
import os

# Add libezgripper to path
libezgripper_path = os.path.join(os.path.dirname(__file__), 'libezgripper')
sys.path.insert(0, libezgripper_path)

from libezgripper import create_connection, create_gripper, load_config


class EZGripperDriver(Node):
    """ROS2 driver for EZGripper using Protocol 2.0 hardware"""

    def __init__(self):
        super().__init__('ezgripper_driver')
        
        # Parameters
        self.declare_parameter('port', '/dev/ttyUSB0')
        self.declare_parameter('baudrate', 1000000)
        self.declare_parameter('servo_ids', [1])
        self.declare_parameter('side', 'left')
        self.declare_parameter('update_rate', 50.0)
        
        self.port = self.get_parameter('port').value
        self.baudrate = self.get_parameter('baudrate').value
        self.servo_ids = self.get_parameter('servo_ids').value
        self.side = self.get_parameter('side').value
        self.update_rate = self.get_parameter('update_rate').value
        
        # State variables
        self.current_position = 0.0
        self.current_effort = 0.0
        self.is_calibrated = False
        self.lock = threading.Lock()
        
        # Initialize hardware
        self._init_hardware()
        
        # Setup ROS2 interfaces
        self._setup_ros2_interfaces()
        
        self.get_logger().info(f'EZGripper V2 driver initialized: {self.side}')

    def _init_hardware(self):
        """Initialize Protocol 2.0 hardware layer"""
        try:
            # Load config
            try:
                config = load_config()
                self.get_logger().info('Loaded hardware configuration')
            except Exception as e:
                self.get_logger().warning(f'Could not load config: {e}, using defaults')
                config = None
            
            # Create connection
            self.get_logger().info(f'Connecting to {self.port} at {self.baudrate} baud')
            self.connection = create_connection(self.port, self.baudrate)
            
            # Create gripper
            self.gripper = create_gripper(
                self.connection, 
                self.side, 
                self.servo_ids, 
                config
            )
            
            # Calibrate
            self.get_logger().info('Calibrating gripper...')
            calibration_result = self.gripper.calibrate()
            if calibration_result:
                self.is_calibrated = True
                self.get_logger().info('Calibration successful')
            else:
                self.get_logger().warning('Calibration reported issues')
            
            # Open gripper
            self.get_logger().info('Opening gripper...')
            self.gripper.open()
            time.sleep(1.0)
            
            self.get_logger().info('Hardware initialization complete')
            
        except Exception as e:
            self.get_logger().error(f'Hardware initialization failed: {e}')
            raise

    def _setup_ros2_interfaces(self):
        """Setup ROS2 publishers, actions, and services"""
        
        # Action server for gripper control
        self.action_server = ActionServer(
            self,
            GripperCommand,
            f'ezgripper_{self.side}/gripper_cmd',
            execute_callback=self._execute_callback,
            goal_callback=self._goal_callback,
            cancel_callback=self._cancel_callback,
            callback_group=self.get_callback_group()
        )
        
        # Joint state publisher
        self.joint_state_pub = self.create_publisher(
            JointState,
            f'ezgripper_{self.side}/joint_states',
            10,
            callback_group=self.get_callback_group()
        )
        
        # Diagnostics publisher
        self.diag_pub = self.create_publisher(
            DiagnosticArray,
            '/diagnostics',
            10,
            callback_group=self.get_callback_group()
        )
        
        # Calibration service
        self.calibrate_srv = self.create_service(
            Empty,
            f'ezgripper_{self.side}/calibrate',
            self._calibrate_callback,
            callback_group=self.get_callback_group()
        )
        
        # State update timer
        self.timer = self.create_timer(
            1.0 / self.update_rate,
            self._publish_state,
            callback_group=self.get_callback_group()
        )
        
        # Diagnostics timer (lower frequency)
        self.diag_timer = self.create_timer(
            1.0,
            self._publish_diagnostics,
            callback_group=self.get_callback_group()
        )

    def _goal_callback(self, goal_request):
        """Accept all goal requests"""
        self.get_logger().info('Received goal request')
        return GoalResponse.ACCEPT

    def _cancel_callback(self, goal_handle):
        """Accept cancel requests"""
        self.get_logger().info('Received cancel request')
        return CancelResponse.ACCEPT

    def _execute_callback(self, goal_handle):
        """Execute gripper command"""
        goal = goal_handle.request
        
        self.get_logger().info(
            f'Executing: position={goal.command.position:.3f}, '
            f'effort={goal.command.max_effort:.3f}'
        )
        
        try:
            # Convert ROS2 command to hardware command
            position_pct = self._ros2_position_to_percent(goal.command.position)
            effort_pct = self._ros2_effort_to_percent(goal.command.max_effort)
            
            # Execute command
            with self.lock:
                self.gripper.goto_position(position_pct, effort_pct)
                self.current_position = position_pct
                self.current_effort = effort_pct
            
            # Wait for completion
            time.sleep(0.5)
            
            goal_handle.succeed()
            
            result = GripperCommand.Result()
            result.position = goal.command.position
            result.effort = goal.command.max_effort
            result.reached_goal = True
            result.stalled = False
            
            self.get_logger().info('Goal completed successfully')
            return result
            
        except Exception as e:
            self.get_logger().error(f'Goal execution failed: {e}')
            goal_handle.abort()
            
            result = GripperCommand.Result()
            result.position = goal.command.position
            result.effort = goal.command.max_effort
            result.reached_goal = False
            result.stalled = True
            
            return result

    def _calibrate_callback(self, request, response):
        """Handle calibration service"""
        self.get_logger().info('Calibration service called')
        try:
            with self.lock:
                calibration_result = self.gripper.calibrate()
                if calibration_result:
                    self.is_calibrated = True
                    self.get_logger().info('Calibration successful')
                else:
                    self.get_logger().warning('Calibration reported issues')
            return response
        except Exception as e:
            self.get_logger().error(f'Calibration failed: {e}')
            return response

    def _publish_state(self):
        """Publish joint states"""
        try:
            with self.lock:
                position_pct = self.gripper.get_position()
            
            # Convert to ROS2 joint state
            msg = JointState()
            msg.header.stamp = self.get_clock().now().to_msg()
            msg.name = [f'{self.side}_ezgripper_finger_joint']
            msg.position = [self._percent_to_ros2_position(position_pct)]
            msg.effort = [self.current_effort]
            
            self.joint_state_pub.publish(msg)
            
        except Exception as e:
            self.get_logger().error(f'Failed to publish state: {e}')

    def _publish_diagnostics(self):
        """Publish diagnostic information"""
        try:
            msg = DiagnosticArray()
            msg.header.stamp = self.get_clock().now().to_msg()
            
            status = DiagnosticStatus()
            status.name = f'EZGripper {self.side}'
            status.hardware_id = f'{self.port}'
            status.level = DiagnosticStatus.OK
            
            # Add diagnostic values
            values = [
                KeyValue(key='position', value=str(self.current_position)),
                KeyValue(key='effort', value=str(self.current_effort)),
                KeyValue(key='calibrated', value=str(self.is_calibrated)),
                KeyValue(key='servo_ids', value=str(self.servo_ids)),
            ]
            
            # Add temperature if available
            try:
                temps = self.gripper.get_temperatures()
                if temps:
                    values.append(KeyValue(key='temperature', value=str(temps[0])))
            except:
                pass
            
            status.values = values
            msg.status = [status]
            
            self.diag_pub.publish(msg)
            
        except Exception as e:
            self.get_logger().error(f'Failed to publish diagnostics: {e}')

    def _ros2_position_to_percent(self, position):
        """Convert ROS2 position (meters) to percentage (0-100)"""
        # ROS2: 0.0 = closed, 0.1 = open
        # Hardware: 0 = closed, 100 = open
        return self._remap(position, 0.0, 0.1, 0.0, 100.0)

    def _ros2_effort_to_percent(self, effort):
        """Convert ROS2 effort (Newtons) to percentage (0-100)"""
        # ROS2: 0.0 = no effort, 100.0 = max effort
        # Hardware: 0 = no effort, 100 = max effort
        return self._remap(effort, 0.0, 100.0, 0.0, 100.0)

    def _percent_to_ros2_position(self, percent):
        """Convert percentage to ROS2 position"""
        return self._remap(percent, 0.0, 100.0, 0.0, 0.1)

    def _remap(self, x, in_min, in_max, out_min, out_max):
        """Linear mapping function"""
        return (x - in_min) * (out_max - out_min) / (in_max - in_min) + out_min


def main(args=None):
    rclpy.init(args=args)
    
    try:
        driver = EZGripperDriver()
        
        # Use multi-threaded executor for better performance
        executor = MultiThreadedExecutor()
        executor.add_node(driver)
        
        try:
            executor.spin()
        except KeyboardInterrupt:
            pass
        finally:
            driver.get_logger().info('Shutting down driver')
            executor.shutdown()
            
    except Exception as e:
        print(f'Failed to initialize driver: {e}')
        return 1
    finally:
        rclpy.shutdown()
    
    return 0


if __name__ == '__main__':
    import sys
    sys.exit(main())
