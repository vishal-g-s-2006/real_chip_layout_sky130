
import cocotb
from cocotb.clock import Clock
from cocotb.triggers import RisingEdge, FallingEdge, Timer


@cocotb.test()
async def test_loadable_counter(dut):

    # Initialize all inputs before starting the clock
    dut.ena.value = 1
    dut.rst_n.value = 0
    dut.ui_in.value = 0
    dut.uio_in.value = 0

    # Start clock
    cocotb.start_soon(
        Clock(dut.clk, 10, unit="us").start()
    )

    # Test 1: Synchronous active-low reset
    await RisingEdge(dut.clk)
    await Timer(1, unit="ns")

    assert int(dut.uo_out.value) == 0, \
        "Counter reset failed"

    # Test 2: Parallel load value 25
    await FallingEdge(dut.clk)
    dut.rst_n.value = 1
    dut.ui_in.value = 25
    dut.uio_in.value = 1

    await RisingEdge(dut.clk)
    await Timer(1, unit="ns")

    assert int(dut.uo_out.value) == 25, \
        "Parallel load failed"

    # Test 3: Counter increment
    await FallingEdge(dut.clk)
    dut.uio_in.value = 0

    await RisingEdge(dut.clk)
    await Timer(1, unit="ns")

    assert int(dut.uo_out.value) == 26, \
        "First increment failed"

    await FallingEdge(dut.clk)

    await RisingEdge(dut.clk)
    await Timer(1, unit="ns")

    assert int(dut.uo_out.value) == 27, \
        "Second increment failed"

    # Test 4: Load maximum value 255
    await FallingEdge(dut.clk)
    dut.ui_in.value = 255
    dut.uio_in.value = 1

    await RisingEdge(dut.clk)
    await Timer(1, unit="ns")

    assert int(dut.uo_out.value) == 255, \
        "Loading maximum value failed"

    # Test 5: Overflow from 255 to 0
    await FallingEdge(dut.clk)
    dut.uio_in.value = 0

    await RisingEdge(dut.clk)
    await Timer(1, unit="ns")

    assert int(dut.uo_out.value) == 0, \
        "Counter overflow failed"

    dut._log.info("All loadable counter tests passed!")


