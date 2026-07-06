# Servo Protocol Upgrade Guide

If your EZGripper servos are using Protocol 1.0, upgrade them to Protocol 2.0 for use with this driver.

## Check Current Protocol

Connect your EZGripper and check the current protocol:
- Protocol 1.0: Older servos (RX series, old MX series)
- Protocol 2.0: Modern servos (MX series, X series)

## Upgrade Using Dynamixel Wizard

### 1. Download Dynamixel Wizard

Download from: [Robotis e-Manual](https://emanual.robotis.com/docs/en/software/dynamixel/dynamixel_wizard2/)

### 2. Connect Servo

- Connect EZGripper via USB
- Open Dynamixel Wizard
- Select the correct COM port
- Click "Connect"

### 3. Change Protocol

1. **Select your servo** from the list
2. **Go to "Control Table"** tab
3. **Find "Protocol Version"** (address 0)
4. **Change value from 1 to 2**
5. **Click "Save"** or "Write"
6. **Reboot the servo** (disconnect/reconnect power)

### 4. Verify

- Reconnect in Dynamixel Wizard
- Check that Protocol Version shows 2
- Test communication with ping

## Multiple Servos

Repeat for each servo in your EZGripper:
- Single gripper: 1 servo
- Dual gripper: 2 servos  
- Triple gripper: 3 servos

## Troubleshooting

### Communication Error
- Check USB connection
- Verify correct COM port
- Try different baud rate (default: 1 Mbps)

### Protocol Change Failed
- Ensure servo is powered
- Try rebooting servo
- Check servo model supports Protocol 2.0

### Need Help?

- [Dynamixel Wizard Manual](https://emanual.robotis.com/docs/en/software/dynamixel/dynamixel_wizard2/)
- [SAKE Robotics Support](https://sakerobotics.com/)
