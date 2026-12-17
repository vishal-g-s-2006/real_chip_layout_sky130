
# Week 1 - 8-bit Synchronous Loadable Counter

## Project Overview

This project implements an 8-bit synchronous loadable counter using Verilog HDL for the Tiny Tapeout platform.

## Design Features

- 8-bit counter.
- Parallel data loading.
- Synchronous active-low reset.
- Clock-based incrementing.
- Overflow handling from 255 to 0.

## Pinout

| Pin | Function |
|---|---|
| ui_in[7:0] | Parallel load data |
| uo_out[7:0] | Counter output |
| uio_in[0] | Load enable |
| uio_in[7:1] | Unused inputs |
| uio_out[7:0] | Unused outputs |
| uio_oe[7:0] | Output enable, all zero |
| clk | Clock |
| rst_n | Active-low reset |
| ena | Design enable |

## Test Verification

The Cocotb testbench checks:

1. Counter reset to zero.
2. Loading the value 25.
3. Incrementing from 25 to 26 and 27.
4. Loading the maximum value 255.
5. Overflow from 255 to zero.

## Conclusion

The Week 1 implementation establishes the RTL architecture and verification environment for an 8-bit synchronous loadable counter.
