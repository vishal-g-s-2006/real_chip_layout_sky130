
# 8-bit Synchronous Loadable Counter

## How it works

This project implements an 8-bit synchronous loadable counter using Verilog.

The counter supports three main operations:

1. Synchronous active-low reset.
2. Parallel loading of an 8-bit input value.
3. Automatic incrementing on every rising edge of the clock.

### Input signals

- ui_in[7:0]: 8-bit parallel load data.
- uio_in[0]: Load enable signal.
- rst_n: Active-low synchronous reset.
- clk: Clock input.
- ena: Design enable.

### Output signals

- uo_out[7:0]: Current counter value.
- uio_out[7:0]: Unused bidirectional output path.
- uio_oe[7:0]: All zeros, configuring bidirectional pins as inputs.

### Operation

The counter follows this priority:

1. When rst_n is low, the counter resets to zero at the next rising clock edge.
2. When ena and uio_in[0] are high, the counter loads ui_in.
3. When ena is high and load is low, the counter increments by one.
4. When ena is low, the counter holds its previous value.

The counter automatically wraps from 255 to 0.

## How to test

The design is verified using Cocotb and Icarus Verilog.

Run the following commands:

```bash
cd test
make -B
```

The testbench verifies:

1. Synchronous active-low reset.
2. Parallel loading of the value 25.
3. Counter increment operation.
4. Loading the maximum value 255.
5. Counter overflow from 255 to 0.

All tests must pass for successful RTL verification.

## External hardware

No external hardware is required for RTL simulation.

The design uses the standard Tiny Tapeout interface.

