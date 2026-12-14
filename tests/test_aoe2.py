import unittest

from aoe2_mcp import profile, server


class SoloTest(unittest.TestCase):
    def test_explicit_fixed_signals_only(self):
        commands = profile.configure(server.parse([]))[0]
        self.assertNotIn("ally_wood", commands)
        with_ally = profile.configure(server.parse(["--solo-ally"]))[0]
        self.assertEqual(
            {seq for key, seq in with_ally.items() if key.startswith("ally_")},
            {("enter", v, "enter") for v in "13456"},
        )
        self.assertNotIn("ally_wood", commands)
