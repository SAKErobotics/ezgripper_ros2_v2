from setuptools import setup
import os
from glob import glob

package_name = 'ezgripper_ros2_v2'

setup(
    name=package_name,
    version='2.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['config/ezgripper.yaml']),
        ('share/' + package_name + '/launch', glob('launch/*.launch.py')),
        ('share/ament_index/resource_index/package_run_dependencies',
            ['resource/' + package_name + '/dependencies']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='SAKE Robotics',
    maintainer_email='support@sakerobotics.com',
    description='Modern ROS2 driver for SAKE Robotics EZGripper',
    license='BSD',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'ezgripper_driver = ezgripper_ros2_v2.ezgripper_driver:main',
        ],
    },
)
