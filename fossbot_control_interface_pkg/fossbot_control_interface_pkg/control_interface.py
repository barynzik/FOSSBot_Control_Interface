import rclpy
from rclpy.node import Node
from .control_interface_gui import SendCommand, window_creation
from geometry_msgs.msg import Twist
from rclpy.parameter import Parameter
class ControlPublisher(Node):

    def __init__(self):
        super().__init__('control_publisher')
        self.publisher_ = self.create_publisher(Twist, '/cmd_vel', 10)
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.declare_parameter('forward_speed')
        self.declare_parameter('backward_speed')
        self.declare_parameter('rotational_speed_clockwise')
        self.declare_parameter('rotational_speed_counter_clockwise')

    def timer_callback(self):
        command_for_movement_node = SendCommand()
        if command_for_movement_node == 'forward':
            self.linear_speed = self.get_parameter('forward_speed').value
            self.angular_speed = 0.0
        if command_for_movement_node == 'backward':
            self.linear_speed = self.get_parameter('backward_speed').value
            self.angular_speed = 0.0
        if command_for_movement_node == 'left':
            self.linear_speed = 0.0
            self.angular_speed = self.get_parameter('rotational_speed_counter_clockwise').value
        if command_for_movement_node == 'right':
            self.linear_speed = 0.0
            self.angular_speed = self.get_parameter('rotational_speed_clockwise').value
        if command_for_movement_node == 'stop':
            self.linear_speed = 0.0
            self.angular_speed = 0.0
        msg = Twist()
        msg.linear.x = self.linear_speed
        msg.angular.z = self.angular_speed
        self.publisher_.publish(msg)
        self.get_logger().info('Publishing: "%s"' % msg.linear.x)
        self.get_logger().info('Publishing: "%s"' % msg.angular.z)

def main(args=None):
    rclpy.init(args=args)

    control_publisher = ControlPublisher()

    def process_ros():
        rclpy.spin_once(control_publisher, timeout_sec=0)
    window_creation(process_ros)
    # Destroy the node explicitly
    # (optional - otherwise it will be done automatically
    # when the garbage collector destroys the node object)
    control_publisher.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()