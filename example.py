import smbus
from mcp23017 import *
from time import sleep

# Connect to address 20 on bus 11
mcp = MCP23017(0x20, smbus.SMBus(11))

# Set all pins as inputs
mcp.set_all_input()

# Except the status LED as an output
mcp.pin_mode(GPA7, OUTPUT)

# Turn the LED on
mcp.digital_write(GPA7, HIGH)

# TODO: Is there a better way to call
# Sets up internal pull-ups
mcp.i2c.write_to(0x20, GPPUA, HIGH)

# For the push buttons, set the inverse polarity, so activation reads high
mcp.set_bit_enabled(IPOLA, GPA0, True) # Rotary button press
mcp.set_bit_enabled(IPOLA, GPA1, True) # STAT
mcp.set_bit_enabled(IPOLA, GPA2, True) # ITEM
mcp.set_bit_enabled(IPOLA, GPA3, True) # DATA
mcp.set_bit_enabled(IPOLA, GPA4, True) # Rotary A
mcp.set_bit_enabled(IPOLA, GPA5, True) # Rotary B

