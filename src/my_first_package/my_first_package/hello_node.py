import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from std_msgs.msg import Int32

class HelloNode(Node):
	def __init__(self):
		super().__init__("hello_node")
		self.counter = 1
		self.publisher =self.create_publisher(
			String,
			"hello_world",
			10
		)
		self.publisher2 = self.create_publisher(
			Int32,
			"counter_value",
			10
		)
		self.timer = self.create_timer(1.0, self.publish_hello)
		self.timer2 = self.create_timer(1.0, self.publish_counter)

	def publish_hello(self):
		msg=String()
		msg.data = f"Hello world {self.counter}"
		self.publisher.publish(msg)
		self.get_logger().info(f"{msg.data}")
		self.counter+=1

	def publish_counter(self):
		msg2=Int32()
		msg2.data = self.counter
		self.publisher2.publish(msg2)

def main(args=None):
		rclpy.init(args=args)
		node = HelloNode()
		rclpy.spin(node)
		rclpy.shutdown()

if __name__=="__main__":
	main()
