# Week 2 – Synthesis, Placement and Routing

## 1. Project Overview

The RTL design `tt_um_vishal_g_s_pwm` was taken through the Sky130 RTL-to-GDS flow using the Tiny Tapeout GitHub Actions workflow.

The flow includes synthesis, floorplanning, placement, clock-tree synthesis, routing and physical verification.

## 2. Synthesis Results

| Parameter | Result |
|---|---:|
| Total synthesized cells | 58 |
| Total cell area | 540.5184 µm² |
| Sequential cells | 8 |
| Sequential area | 170.1632 µm² |
| Sequential area percentage | 31.48% |

The synthesis generated 8 flip-flops (`dfxtp_2`) for the 8-bit counter and combinational standard cells for its control and arithmetic logic.

## 3. Physical Design Results

| Stage | Result |
|---|---:|
| Die area | 17,954.7 µm² |
| Core area | 16,493.3 µm² |
| Floorplan utilization | 3.28% |
| Global placement utilization | 4.98% |
| Detailed placement utilization | 5.71% |
| Detailed placement violations | 0 |
| Estimated wire length | 1,372.4 µm |

## 4. Clock Tree Synthesis

| Parameter | Result |
|---|---:|
| Clock roots | 1 |
| Clock buffers inserted | 3 |
| Clock subnets | 3 |
| Clock sinks | 8 |

Three `sky130_fd_sc_hd__clkbuf_16` cells were inserted to distribute the clock signal to the sequential elements.

## 5. Physical Verification

- Magic DRC violations: 0
- Magic LEF read: Passed
- KLayout FEOL checks: Passed
- KLayout BEOL checks: Passed
- KLayout off-grid checks: Passed
- Pin and boundary checks: Passed
- Power pin checks: Passed
- Verilog syntax check: Passed

## 6. Warning Analysis

The flow reported several warnings:

- Generic SDC files were used because project-specific PnR and signoff SDC files were not configured.
- Duplicate timing-library loading messages were reported.
- Two floating nets were detected.
- Some LEF58 enclosure rules were skipped because of router support limitations.
- IR-drop analysis may be inaccurate because `VSRC_LOC_FILES` was not configured.
- Antenna information was missing for some top-level pins.
- Maximum slew violations were reported in the `max_ss_100C_1v60` corner.

These warnings did not prevent GDS generation. However, floating nets, maximum slew violations, antenna checks and timing constraints should be investigated before considering the design ready for manufacturing.

## 7. Learning Outcomes

- Understood the RTL-to-GDS physical design flow.
- Learned how synthesis converts RTL into standard cells.
- Understood floorplanning and placement utilization.
- Learned how clock-tree synthesis distributes the clock.
- Examined physical verification reports and warning logs.
- Generated and inspected the final GDS layout.

## 8. Output

Final GDS file: `tt_um_vishal_g_s_pwm.gds`

File size: 787 KB
