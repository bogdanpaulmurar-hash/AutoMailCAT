"""Journal cache, day summary, accent removal and the sweep while the day is not confirmed."""
import tempfile
import unittest
from datetime import date
from pathlib import Path

from amc import model, textmatch
from amc.demo import create_demo_team
from amc.mailbox import DemoMailbox
from amc.store import TeamStore
from amc.worker import TeamWorker


class SpeedTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.store = TeamStore(Path(self.tmp.name) / "team")
        create_demo_team(self.store)
        self.today = date.today()

    def tearDown(self):
        self.tmp.cleanup()

    def add(self, **entry):
        self.store.journal_append(self.today, entry)

    def test_journal_cache_sees_new_lines(self):
        self.add(id="1", conv="c1", agent="ana", status="ok")
        self.assertEqual(len(self.store.journal(self.today)), 1)
        self.add(id="2", conv="c1", agent="dan", status="ok")
        self.assertEqual(len(TeamStore(self.store.folder).journal(self.today)), 2)
        self.assertEqual(self.store.thread_owners(), {"c1": "dan"})

    def test_day_summary_counts_each_mail_once(self):
        self.add(id="1", agent="ana", status="ok", step="rotation")
        self.add(id="1", agent="dan", status="reassigned", step="reassigned")
        self.add(id="2", agent="", status="ok", step="fallback")
        self.add(id="3", status="error")
        self.add(id="4", status="error")
        self.add(id="4", agent="ana", status="ok", step="rotation")
        self.assertEqual(self.store.day_summary(self.today),
                         {"total": 3, "by_agent": {"dan": 1, "ana": 1}, "fallback": 1, "errors": 1})

    def test_accents(self):
        self.assertEqual(textmatch.normalize("ĂÂÎȘȚ şţ Factură Mureșan"), "aaist st factura muresan")
        self.assertEqual(textmatch.normalize("Plain TEXT, 42!"), "plain text 42")

    def test_held_mail_is_read_once_and_assigned_after_confirmation(self):
        box = DemoMailbox(self.store.folder)
        for _ in range(3):
            box.add_mail({"subject": "Întrebare", "body": "Salut"})
        w = TeamWorker(str(self.store.folder), demo=True)
        w.mailbox = box
        reads = []
        read = box.read
        box.read = lambda i: (reads.append(i), read(i))[1]
        team = self.store.team()
        for _ in range(4):
            w._sweep(team)
        self.assertEqual((len(reads), w.waiting), (3, 3))
        agents, _ = self.store.agents()
        plan = model.empty_plan(agents, self.today)
        plan["confirmed"] = True
        self.store.save_plan(self.today, plan, None)
        w._sweep(team)
        self.assertEqual((w.waiting, len(self.store.journal(self.today))), (0, 3))


if __name__ == "__main__":
    unittest.main()
