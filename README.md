# 🚦 BuildLight: Physical CI/CD Status Indicator

*Because watching build pipelines fail shouldn't be confined to your screen.*

## What is this?

BuildLight transforms your development workflow by bringing build status into the physical world. Using Arduino-controlled RGB LEDs, your team can see the health of your CI/CD pipeline at a glance - no more constant browser tab checking or Slack notification fatigue.

**Green = All good** 🟢  
**Red = Something's broken** 🔴  
**Blue = In progress** 🔵  

## The Stack

- **Hardware**: Arduino UNO + BlinkM RGB LED modules (ThingM)
- **Firmware**: C++ with CmdMessenger for serial communication
- **Backend**: Python Flask server with REST API
- **Integration**: Works with Jenkins, XCode Server, or any CI/CD system that can make HTTP requests

## Why Build This?

In an era where most feedback is digital, there's something satisfying about physical indicators. Plus:

- **Ambient awareness**: See build status in your peripheral vision
- **Team visibility**: Everyone knows when builds are broken
- **Satisfying**: Physical feedback loops feel good
- **Learning opportunity**: IoT + CI/CD integration in one project

## Quick Start

### Hardware Setup
1. Wire three BlinkM modules to Arduino UNO (I2C on pins A4/A5)
2. Address each module with unique I2C addresses:
   - Green: `0x09`
   - Blue: `0x0A` 
   - Black: `0x0B`
3. Upload firmware from `sketches/LightCommands/`

### Software Setup
```bash
# Run with real hardware
python python/RunLightServer.py

# Run mock server for testing
python python/BuildLightMockServer.py
```

### Integration
Send POST requests to update build status:
```bash
curl -X POST http://localhost:5000/Mobile/Success
curl -X POST http://localhost:5000/Web/Failed
```

## Project Architecture

The system follows a clean separation of concerns:

- **BuildLight.py**: Low-level Arduino serial communication
- **BuildLightServer.py**: Flask web API wrapper  
- **TPCBuildLight.py**: High-level project/status mapping
- **Arduino firmware**: I2C LED control with command protocol

## Development Journey

This project started as an exploration of:
1. **Hardware-software integration** (Arduino ↔ Python)
2. **I2C communication** with multiple addressable devices
3. **REST API design** for CI/CD webhooks
4. **Serial protocol** development and error handling

## Future Enhancements

- [ ] Wireless connectivity (WiFi module)
- [ ] Multiple project support with light arrays
- [ ] Custom LED patterns and animations
- [ ] Web dashboard for configuration
- [ ] Integration with modern CI platforms (GitHub Actions, GitLab CI)

## Hardware Requirements

- Arduino UNO (or compatible)
- 3x BlinkM RGB LED modules
- Jumper wires
- Breadboard or custom PCB
- USB cable for Arduino connection

*Built as a portfolio project to demonstrate full-stack IoT development skills.*