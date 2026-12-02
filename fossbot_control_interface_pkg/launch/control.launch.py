from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    control_node = Node(
    package='fossbot_control_interface_pkg',
    executable='control_interface',
    name='fossbot_control_interface',
    output='screen',
    
    parameters=[
        {'forward_speed': 0.2},
        {'backward_speed': -0.2},
        {'rotational_speed_counter_clockwise': 0.2},
        {'rotational_speed_clockwise': -0.2}
    ]   
)
    return LaunchDescription([control_node])