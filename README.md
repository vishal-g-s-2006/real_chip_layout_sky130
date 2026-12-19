# 8-Bit Synchronous Loadable Counter – RTL to GDSII

[![Verilog](https://img.shields.io/badge/HDL-Verilog-blue)](https://en.wikipedia.org/wiki/Verilog)
[![Technology](https://img.shields.io/badge/Technology-Sky130-orange)](https://skywater-pdk.readthedocs.io/)
[![Verification](https://img.shields.io/badge/Verification-Cocotb-green)](https://www.cocotb.org/)
[![ASIC Flow](https://img.shields.io/badge/ASIC%20Flow-LibreLane-purple)](https://librelane.readthedocs.io/)

## Overview

This project implements an **8-bit Synchronous Loadable Counter** using Verilog HDL for the Tiny Tapeout platform.

The design supports synchronous active-low reset, parallel data loading, and automatic counting. It is developed using an open-source RTL-to-GDSII flow targeting the SkyWater SKY130 process design kit.

The project covers the fundamental stages of digital ASIC design, from RTL development and functional verification to synthesis and physical design.

## Features

- 8-bit synchronous counter.
- Synchronous active-low reset.
- 8-bit parallel data loading.
- Clock-driven increment operation.
- Counter overflow handling (255 → 0).
- Enable-controlled operation.
- Cocotb-based functional verification.
- Open-source ASIC implementation flow.

## Architecture

The counter supports the following operations:

| Priority | Condition | Operation |
|---|---|---|
| 1 | `rst_n = 0` | Reset counter to 0 |
| 2 | `ena = 1`, `uio_in[0] = 1` | Load input data |
| 3 | `ena = 1`, `uio_in[0] = 0` | Increment counter |
| 4 | `ena = 0` | Hold previous value |

All sequential operations occur on the rising edge of the clock.

## Pin Configuration

### Inputs

| Signal | Width | Description |
|---|---:|---|
| `ui_in[7:0]` | 8-bit | Parallel data input |
| `uio_in[0]` | 1-bit | Load enable |
| `clk` | 1-bit | Clock input |
| `rst_n` | 1-bit | Active-low synchronous reset |
| `ena` | 1-bit | Design enable |

### Outputs

| Signal | Width | Description |
|---|---:|---|
| `uo_out[7:0]` | 8-bit | Current counter value |
| `uio_out[7:0]` | 8-bit | Bidirectional output data |
| `uio_oe[7:0]` | 8-bit | Bidirectional output enable |

The bidirectional pins are configured as inputs by default because their output-enable signals are zero.

## RTL Design

The design is implemented in Verilog HDL.

Main design file:

```text
src/project.v
```

The RTL contains the counter register, synchronous reset logic, parallel loading logic, and incrementing logic.

## Verification

Functional verification is performed using **Cocotb and Icarus Verilog**.

The testbench checks:

1. Synchronous active-low reset.
2. Parallel loading of input data.
3. Counter increment operation.
4. Loading the maximum value (255).
5. Counter overflow from 255 to 0.

### Run RTL Simulation

```bash
cd test
make -B
```

## RTL-to-GDSII Flow

This project uses the Tiny Tapeout infrastructure and open-source ASIC design tools.

The implementation flow includes:

1. RTL Design – Verilog HDL.
2. Functional Verification – Cocotb.
3. RTL Synthesis – Yosys.
4. Floorplanning and Placement.
5. Clock Tree Synthesis.
6. Routing.
7. Physical Verification.
8. GDSII Generation.

The flow targets the SkyWater SKY130 PDK through LibreLane.

## Project Structure

```text
real_chip_layout_sky130/
│
├── src/
│   └── project.v
│
├── test/
│   ├── test.py
│   ├── tb.v
│   ├── Makefile
│   └── requirements.txt
│
├── docs/
│   ├── info.md
│   └── week1.md
│
├── info.yaml
├── README.md
└── LICENSE
```

## Tools and Technologies

- **HDL:** Verilog
- **Simulation:** Icarus Verilog
- **Verification:** Cocotb
- **Waveform Analysis:** GTKWave
- **Synthesis:** Yosys
- **Physical Design:** LibreLane
- **Technology:** SkyWater SKY130 PDK
- **Version Control:** Git and GitHub
- **Automation:** GitHub Actions

## Learning Outcomes

Through this project, I aim to gain practical experience in:

- RTL design using Verilog HDL.
- Sequential circuit design.
- Synchronous reset and enable logic.
- Functional verification using Cocotb.
- RTL synthesis and ASIC implementation.
- Understanding the RTL-to-GDSII design flow.
- Working with open-source VLSI tools.

## Author

**Vishal G S**

Electronics and Communication Engineering  
VLSI Design Enthusiast

GitHub: [@vishal-g-s-2006](https://github.com/vishal-g-s-2006)

---

*This project is developed as a hands-on learning exercise to understand digital RTL design and the open-source ASIC implementation flow using Tiny Tapeout and SkyWater SKY130.*
