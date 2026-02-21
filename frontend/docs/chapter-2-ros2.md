---
sidebar_position: 3
---

# Chapter 2: ROS 2 Fundamentals

## Robot Operating System (ROS 2) Overview

ROS 2 (Robot Operating System 2) is a flexible framework for writing robot software. It's a collection of tools, libraries, and conventions that aim to simplify the task of creating complex and robust robot behavior across a wide variety of robot platforms.

## Key Concepts

### Nodes
Nodes are processes that perform computation. ROS 2 is designed to be modular, allowing nodes to be distributed across multiple physical machines if needed.

### Topics and Messages
Communication between nodes happens through topics, which use a publish-subscribe model. Messages are the data structures that are passed between nodes.

### Services
Services provide a request-response communication pattern between nodes.

### Actions
Actions are a goal-oriented communication pattern that includes feedback and status updates.

## ROS 2 Architecture

### DDS (Data Distribution Service)
ROS 2 uses DDS as the underlying middleware for communication. This enables:
- Real-time performance
- Scalability
- Language independence
- Platform independence

### Client Libraries
ROS 2 supports multiple client libraries:
- rclcpp (C++)
- rclpy (Python)
- rcl (C)

## Practical Example: Creating a Publisher and Subscriber

### Publisher Node
```python
import rclpy
from std_msgs.msg import String

def main(args=None):
    rclpy.init(args=args)
    node = rclpy.create_node('talker')
    publisher = node.create_publisher(String, 'topic', 10)

    def timer_callback():
        msg = String()
        msg.data = 'Hello World'
        publisher.publish(msg)

    timer = node.create_timer(0.5, timer_callback)

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

### Subscriber Node
```python
import rclpy
from std_msgs.msg import String

def main(args=None):
    rclpy.init(args=args)
    node = rclpy.create_node('listener')

    def callback(msg):
        print(f'I heard: {msg.data}')

    subscription = node.create_subscription(
        String, 'topic', callback, 10)

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## ROS 2 Ecosystem

### Common Packages
- rviz2: 3D visualization tool
- ros2_control: Hardware abstraction and control framework
- navigation2: Navigation stack for mobile robots
- moveit2: Motion planning framework

### Build System
ROS 2 uses colcon as the build system, which provides:
- Parallel builds
- Flexible package discovery
- Support for multiple build types

## Best Practices

### Package Organization
Organize your ROS 2 packages around specific functionalities:
- Separate perception packages
- Control packages
- Planning packages
- Application-specific packages

### Lifecycle Management
Use lifecycle nodes for managing complex robot systems with multiple operational states.

### Parameter Management
Use parameter files to configure your nodes without recompilation.