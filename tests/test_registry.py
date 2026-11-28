import unittest
from gii.config import SYSTEMS, DEPARTMENTS, TOTAL_BRANCHES, PLANNED_AGENT_SLOTS
from gii.registry import BRANCH_REGISTRY

class RegistryTests(unittest.TestCase):
    def test_institutional_targets(self):
        self.assertEqual(len(SYSTEMS), 10)
        self.assertEqual(len(DEPARTMENTS), 20)
        self.assertEqual(TOTAL_BRANCHES, 308)
        self.assertEqual(len(BRANCH_REGISTRY), 308)
        self.assertEqual(sum(len(b["agents"]) for b in BRANCH_REGISTRY), PLANNED_AGENT_SLOTS)
        self.assertEqual(len({a["agent_id"] for b in BRANCH_REGISTRY for a in b["agents"]}), 1844)

if __name__ == "__main__":
    unittest.main()
