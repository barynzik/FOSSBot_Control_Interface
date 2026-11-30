# FOSSBot Control Interface

A Python-based graphical control interface for the FOSSBot mobile robot.
# Authors
**Borys Ovsiyenko**
**Pavel Soshko**
The project uses ROS 2 for robot communication and Tkinter for the graphical user interface (GUI).

## Current features

- ROS 2 publisher uses `geometry_msgs/msg/Twist` messages.
- Predefined velocity is being sent to the `/cmd_vel` topic.
- Graphical control panel created with Tkinter.
- Receiving mouse commands and coordinate logging.

The ROS 2 publisher and GUI for now work do not linked. Integration will be done later. 

## GUI controls

| Control | Intended action |
| --- | --- |
| ↑ Forward | Move forward |
| ↓ Backward | Move backward |
| ← Left | Turn left |
| → Right | Turn right |
| + Speed | Increase movement speed |
| STOP | Stop the robot |
| - Speed | Decrease movement speed |

Currently, GUI clicks print the selected command to the terminal, but not sending it to the actual control node.

## Project structure

```text
fossbot_control_interface_pkg/
├── fossbot_control_interface_pkg/
│   ├── __init__.py
│   ├── control_interface.py
│   └── control_interface_gui.py
├── resource/
├── test/
├── LICENSE
├── package.xml
├── setup.cfg
└── setup.py
```

## Requirements

- Python 3
- ROS 2 with `rclpy` and `geometry_msgs`
- Tkinter
- FOSSBotEduSim repository for simulation

## Installation and usage

Clone this repository and copy `fossbot_control_interface_pkg` into the `src` directory of your ROS 2 workspace.

```bash
git clone git@github.com:barynzik/FOSSBot_Control_Interface.git
```

From the ROS 2 workspace, build the package and source the workspace:

```bash
colcon build --symlink-install --packages-select fossbot_control_interface_pkg
source install/setup.bash
```

### Run the ROS 2 publisher

With the simulator running:

```bash
ros2 run fossbot_control_interface_pkg control_interface
```

**The current publisher sends a fixed forward velocity command. Run it in a Gazebo simulation environment**

### Run the GUI

From the root of this repository, in an environment with Tkinter and graphical display support:

```bash
python3 fossbot_control_interface_pkg/fossbot_control_interface_pkg/control_interface_gui.py
```
