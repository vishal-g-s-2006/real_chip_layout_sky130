
import cocotb
from cocotb.clock import Clock
from cocotb.triggers import RisingEdge, FallingEdge, Timer


@cocotb.test()
async def test_loadable_counter(dut):

    # Initialize signals
    dut.clk.value = 0
    dut.ena.value = 1
    dut.rst_n.value = 0
    dut.ui_in.value = 0
    dut.uio_in.value = 0

    # Allow initialization to settle
    await Timer(2, unit="ns")

    # Start clock
    cocotb.start_soon(
        Clock(dut.clk, 10, unit="us").start()
    )

    # Test 1: Hold synchronous reset for two clock cycles
    await RisingEdge(dut.clk)
    await Timer(2, unit="ns")

    await RisingEdge(dut.clk)
    await Timer(2, unit="ns")

    dut._log.info("Output after reset: %s", dut.uo_out.value)

    assert int(dut.uo_out.value) == 0, "Reset failed"

    # Test 2: Load 25
    await FallingEdge(dut.clk)
    dut.rst_n.value = 1
    dut.ui_in.value = 25
    dut.uio_in.value = 1

    await RisingEdge(dut.clk)
    await Timer(2, unit="ns")

    assert int(dut.uo_out.value) == 25, "Load 25 failed"

    # Test 3: Increment
    await FallingEdge(dut.clk)
    dut.uio_in.value = 0

    await RisingEdge(dut.clk)
    await Timer(2, unit="ns")

    assert int(dut.uo_out.value) == 26, "Increment to 26 failed"

    # Test 4: Load maximum value
    await FallingEdge(dut.clk)
    dut.ui_in.value = 255
    dut.uio_in.value = 1

    await RisingEdge(dut.clk)
    await Timer(2, unit="ns")

    assert int(dut.uo_out.value) == 255, "Load 255 failed"

    # Test 5: Overflow
    await FallingEdge(dut.clk)
    dut.uio_in.value = 0

    await RisingEdge(dut.clk)
    await Timer(2, unit="ns")

    assert int(dut.uo_out.value) == 0, "Overflow failed"

    dut._log.info("All counter tests passed!")



