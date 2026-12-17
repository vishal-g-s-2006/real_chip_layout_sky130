

/*
 * Copyright (c) 2026 Vishal G S
 * SPDX-License-Identifier: Apache-2.0
 */

`default_nettype none

module tt_um_vishal_g_s_pwm (
    input  wire [7:0] ui_in,
    output wire [7:0] uo_out,
    input  wire [7:0] uio_in,
    output wire [7:0] uio_out,
    output wire [7:0] uio_oe,
    input  wire       ena,
    input  wire       clk,
    input  wire       rst_n
);

    // 8-bit counter register
    reg [7:0] count;

    // Synchronous active-low reset and loadable counter
    always @(posedge clk) begin
        if (!rst_n)
            count <= 8'b00000000;

        else if (ena && uio_in[0])
            count <= ui_in;

        else if (ena)
            count <= count + 1'b1;
    end

    // Connect counter to output pins
    assign uo_out = count;

    // Bidirectional pins are unused
    assign uio_out = 8'b00000000;
    assign uio_oe  = 8'b00000000;

endmodule

`default_nettype wire

