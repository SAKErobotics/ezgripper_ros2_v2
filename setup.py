from setuptools import setup, find_packages
import os
from glob import glob

package_name = 'ezgripper_ros2_v2'

setup(
    name=package_name,
    version='2.0.0',
    packages=find_packages(exclude=['tests']),
    data_files=[
        ('share/' + package_name + '/launch', glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools', 'ezgripper-dds-interface>=1.0.0'],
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
