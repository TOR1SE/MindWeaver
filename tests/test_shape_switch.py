"""图型就地切换（资料不丢）的单元测试。"""
import tempfile
import unittest
from pathlib import Path

from backend.mindweaver.models import Node
from backend.mindweaver.pipeline import relayout
from backend.mindweaver.store import TaskStore


class TestShapeSwitch(unittest.TestCase):
    def test_update_shape_keeps_structure_and_materials(self):
        tmp = tempfile.mkdtemp()
        store = TaskStore(str(Path(tmp) / "tasks.db"))
        root = Node("root", "中心", 0, [
            Node("n1", "分支", 1, source_ref={"file": "a.md", "snippet": "原文"},
                 refs=[{"title": "L", "url": "https://x", "type": "doc"}],
                 knowledge=["K12"], note="说明"),
        ])
        structure = root.to_dict()
        layout = relayout(root, {"shape": "mindmap"})
        store.save("t1", "测试", {"shape": "mindmap"}, structure,
                   layout.to_dict(), layout.metrics, [])
        for shape in ("flowchart", "fishbone", "mindmap"):
            params = {"shape": shape}
            lay = relayout(Node.from_dict(structure), params)
            store.update_shape("t1", params, lay.to_dict(), lay.metrics)
            t = store.get("t1")
            self.assertEqual(t["params"]["shape"], shape)
            self.assertEqual(t["metrics"]["shape"], shape)
            self.assertEqual(t["structure"], structure)
            self.assertEqual(t["source"], "测试")
        # 只动 params/layout/metrics，不动节点树
        self.assertEqual(store.get("t1")["structure"]["children"][0]
                         ["source_ref"]["snippet"], "原文")
        store.close()


if __name__ == "__main__":
    unittest.main()
