import rclpy
from rclpy.node import Node

from geometry_msgs.msg import Twist

class ControlPublisher(Node):

    def __init__(self):
        super().__init__('control_publisher')
        self.publisher_ = self.create_publisher(Twist, '/cmd_vel', 10)
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)

    def timer_callback(self):
        msg = Twist()
        msg.linear.x = 0.2
        self.publisher_.publish(msg)
        self.get_logger().info('Publishing: "%s"' % msg.linear.x)


def main(args=None):
    rclpy.init(args=args)

    control_publisher = ControlPublisher()

    rclpy.spin(control_publisher)

    # Destroy the node explicitly
    # (optional - otherwise it will be done automatically
    # when the garbage collector destroys the node object)
    control_publisher.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()