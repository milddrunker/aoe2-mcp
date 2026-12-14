"""Parse EcoPartner's small PER subset and simulate the local request rules."""

import shlex
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SINGLE = {"DE-GAME-AGE2", "UP-HUMAN-ALLY"}
RESOURCES = ("food", "wood", "gold", "stone")
PROFILES = {
    1: ("BALANCED", (45, 35, 15, 5)),
    3: ("FOOD", (65, 25, 5, 5)),
    4: ("WOOD", (30, 60, 5, 5)),
    5: ("GOLD", (30, 25, 40, 5)),
    6: ("STONE", (30, 25, 5, 40)),
}


def parse_script(source, symbols):
    """Support only flat facts, flat actions and nested load-if blocks."""
    active, rules, facts, actions = [True], [], None, None
    for line in source.splitlines():
        line = line.split(";", 1)[0].strip()
        if not line:
            continue
        if line.startswith("#load-if-"):
            op, symbol = line.split()
            if op not in {"#load-if-defined", "#load-if-not-defined"}:
                raise ValueError(line)
            active.append(active[-1] and ((symbol in symbols) == (op == "#load-if-defined")))
        elif line == "#end-if" and len(active) > 1:
            active.pop()
        elif not active[-1]:
            continue
        elif line == "(defrule" and facts is None:
            facts = []
        elif line == "=>" and facts and actions is None:
            actions = []
        elif line == ")" and facts and actions:
            rules.append((facts, actions))
            facts, actions = None, None
        elif facts is not None and line.startswith("(") and line.endswith(")"):
            (facts if actions is None else actions).append(tuple(shlex.split(line[1:-1])))
        else:
            raise ValueError(line)
    if len(active) != 1 or facts is not None:
        raise ValueError("Unclosed directive or rule")
    return rules


def simulate(rules, number, sender="1", human=True, allies=True):
    """Exercise the actual taunt conditions over three ticks, including acknowledgement."""
    events = {("taunt-detected", sender, str(number)), ("player-in-game", "1")}
    if human:
        events.add(("player-human", "1"))
    if allies:
        events.update({("stance-toward", "1", "ally"), ("players-stance", "1", "ally")})
    messages, weights = [], {}
    for _ in range(3):
        for facts, actions in rules:
            if not any(f[0] == "taunt-detected" for f in facts) or not set(facts) <= events:
                continue
            for op, key, value in actions:
                if op == "acknowledge-taunt":
                    events.remove(("taunt-detected", key, value))
                elif op == "set-strategic-number":
                    weights[key] = int(value)
                elif op == "chat-to-player" and key == "1":
                    messages.append(value)
                else:
                    raise ValueError(op)
    return messages, weights


class EcoPartnerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        (cls.path,) = ROOT.glob("mods/**/EcoPartner.per")
        cls.script = cls.path.read_text(encoding="ascii")
        cls.rules = parse_script(cls.script, SINGLE)

    def test_install_pair_and_mode_guards(self):
        self.assertEqual(self.path.parts[-4:], ("resources", "_common", "ai", "EcoPartner.per"))
        self.assertEqual(self.path.with_suffix(".ai").read_bytes(), b"")
        self.assertTrue(self.rules)
        for symbols in (
            SINGLE | {"UP-MULTIPLAYER-GAME"},
            SINGLE | {"UP-SCENARIO-GAME"},
            SINGLE - {"UP-HUMAN-ALLY"},
            SINGLE - {"DE-GAME-AGE2"},
        ):
            self.assertEqual(parse_script(self.script, symbols), [])

    def test_all_profiles_and_one_confirmation_per_event(self):
        taunts = [int(f[2]) for facts, _ in self.rules for f in facts if f[0] == "taunt-detected"]
        self.assertCountEqual(taunts, PROFILES)
        for number, (label, target) in PROFILES.items():
            with self.subTest(number=number):
                messages, weights = simulate(self.rules, number)
                self.assertEqual(messages, ["EcoPartner " + label])
                self.assertEqual(
                    weights, {f"sn-{k}-gatherer-percentage": v for k, v in zip(RESOURCES, target)}
                )
                self.assertEqual(sum(weights.values()), 100)

    def test_other_player_or_unrecognized_request_is_ignored(self):
        for options in ({"human": False}, {"allies": False}, {"sender": "2"}):
            self.assertEqual(simulate(self.rules, 4, **options), ([], {}))
        self.assertEqual(simulate(self.rules, 2), ([], {}))

    def test_only_budgeted_economy_and_private_responses(self):
        buildings = set()
        settings = {f"sn-{r}-gatherer-percentage" for r in RESOURCES}
        settings.update({"sn-cap-civilian-builders", "sn-cap-civilian-explorers"})
        for facts, actions in self.rules:
            for op, *params in actions:
                if op in ("build", "train"):
                    self.assertIn(("can-" + op, *params), facts)
                    if op == "build":
                        buildings.add(params[0])
                    else:
                        self.assertEqual(params, ["villager"])
                        self.assertIn(("unit-type-count-total", "villager", "<", "24"), facts)
                elif op == "set-strategic-number":
                    self.assertIn(params[0], settings)
                elif op == "chat-to-player":
                    self.assertEqual(params[0], "1")
                    self.assertIn(("player-human", "1"), facts)
                    self.assertIn(("players-stance", "1", "ally"), facts)
                    self.assertIn(("stance-toward", "1", "ally"), facts)
                    self.assertTrue(params[1].startswith("EcoPartner "))
                else:
                    self.assertIn(op, {"acknowledge-taunt", "disable-self"})
        self.assertEqual(buildings, {"house", "lumber-camp", "mill", "mining-camp", "farm"})
