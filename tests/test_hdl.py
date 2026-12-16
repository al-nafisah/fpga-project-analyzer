"""Regression tests for Verilog parameter and port width evaluation."""
import unittest

from fpalib.hdl import parse_verilog


class VerilogWidthTests(unittest.TestCase):
    def test_xor_and_exponentiation(self):
        for expr, width in [
            ("8 ^ 2", 10),
            ("2 ** 3", 8),
            ("8 ^ 2 + 1", 11),
            ("9 ^ 2 + 1", 10),
            ("(9 ^ 2) + 1", 12),
        ]:
            with self.subTest(expr=expr):
                source = f"module top #(parameter W = {expr})(input wire [W-1:0] data); endmodule"
                module, = parse_verilog(source, "top.v")
                self.assertEqual(module.ports["data"]["w"], width)
