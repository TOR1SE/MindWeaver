"""AI 知识点库、参考链接与离线检索的单元测试。"""
import unittest

from backend.mindweaver.extractor import extract_refs
from backend.mindweaver.knowledge import DEFAULT_DATA, KB, KnowledgeBase


class TestKnowledge(unittest.TestCase):
    def test_stats_and_directions(self):
        s = KB.stats()
        self.assertEqual(s["knowledge_count"], len(KB.items))
        self.assertEqual(s["direction_count"], 4)
        self.assertNotIn("reference_project_count", s)
        self.assertGreaterEqual(s["reference_link_count"], 20)
        self.assertEqual(len(KB.directions()), 4)
        self.assertTrue(all(d["count"] >= 3 for d in KB.directions()))
        self.assertEqual(sum(d["count"] for d in KB.directions()), s["knowledge_count"])

    def test_get_and_related(self):
        k = KB.get("K12")
        self.assertIsNotNone(k)
        self.assertEqual(k["name"], "性能优化与可观测性")
        self.assertTrue(k["references"])
        self.assertTrue(all("url" in r and r["url"].startswith("http") for r in k["references"]))
        self.assertNotIn("projects", k)
        self.assertTrue(KB.related("K12"))
        self.assertIsNone(KB.get("NOPE"))

    def test_list_items(self):
        self.assertGreaterEqual(len(KB.list_items("agent")), 3)
        self.assertEqual(len(KB.list_items("agent")),
                         sum(1 for k in KB.items if k["direction"] == "agent"))
        self.assertEqual(len(KB.list_items(difficulty=3)),
                         sum(1 for k in KB.items if k["difficulty"] == 3))
        self.assertTrue(KB.list_items(query="溯源"))

    def test_search_and_answer(self):
        self.assertEqual(KB.search("引用溯源", 1)[0]["id"], "K06")
        self.assertEqual(KB.search("向量检索", 1)[0]["id"], "K05")
        self.assertEqual(KB.search("MCP 协议", 1)[0]["id"], "K08")
        a = KB.answer("RAG 怎么做", 3)
        self.assertTrue(a["offline"])
        self.assertTrue(a["hits"])
        self.assertTrue(all(h["references"] for h in a["hits"]))
        self.assertNotIn("projects", a["hits"][0])

    def test_references_unique(self):
        r = KB.references()
        urls = [x["url"] for x in r["links"]]
        self.assertEqual(len(urls), len(set(urls)))
        self.assertEqual(r["total_links"], len(urls))
        self.assertNotIn("projects", r)
        self.assertNotIn("total_projects", r)

    def test_markdown_export(self):
        md = KB.to_markdown("rag")
        self.assertIn("https://", md)
        self.assertIn("参考链接", md)
        self.assertNotIn("参考项目", md)
        # 数据文件本身也不能再带课程 / 参考项目字段
        raw = DEFAULT_DATA.read_text(encoding="utf-8")
        self.assertNotIn("reference_projects", raw)
        self.assertNotIn("projects", raw)

    def test_extract_refs(self):
        text = ("- 参考链接：ReAct 论文 https://arxiv.org/abs/2210.03629\n"
                "- 参考链接：MCP 官方文档 https://modelcontextprotocol.io/\n"
                "- 仓库 https://github.com/skwdng/Lyceum\n"
                "- 重复 https://modelcontextprotocol.io/")
        refs = extract_refs(text)
        self.assertEqual(len(refs), 3)
        self.assertEqual(refs[0]["type"], "paper")
        self.assertEqual(refs[2]["type"], "repo")
        self.assertNotIn("参考链接：", refs[0]["title"])

    def test_custom_path(self):
        kb = KnowledgeBase()
        self.assertEqual(kb.stats()["knowledge_count"], KB.stats()["knowledge_count"])


if __name__ == "__main__":
    unittest.main()
