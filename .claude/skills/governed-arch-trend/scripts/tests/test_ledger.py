"""ledger.py 규칙 고정 — docs/근거원장_설계.md 5~6절의 표가 그대로 동작하는지.

실행: python3 -B -m unittest discover -s scripts/tests  (governed-arch-trend 폴더에서)
"""
import datetime as dt
import pathlib
import re
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import ledger as L  # noqa: E402

OPTS = {"Amazon Bedrock AgentCore", "AWS Glue"}
RUBRIC = pathlib.Path(__file__).resolve().parents[5] / "rubric" / "평가축.md"


def claim(cid, value="GA", eff="2026-11-01", grade="A", key="runtime-v2.seoul-region", item="cust.network",
          option="Amazon Bedrock AgentCore", status="current", **kw):
    c = {"claim": cid, "src": "s-" + cid, "area": "AI플랫폼", "option": option, "item": item, "fact_key": key,
         "statement": f"Runtime V2 서울 상태는 {value}", "quote": "now available in Seoul", "value": value,
         "effective": eff, "grade": grade, "status": status}
    c.update(kw)
    return c


class Items(unittest.TestCase):
    def test_32_items(self):
        self.assertEqual(len(L.ITEMS), 32)

    def test_rubric_ids_match(self):
        ids = set(re.findall(r"`([a-z]+\.[a-z]+)`", RUBRIC.read_text(encoding="utf-8")))
        ids = {i for i in ids if i.split(".")[0] in {"cost", "eff", "ops", "trend", "cust", "dp", "ai"}}
        self.assertEqual(ids, set(L.ITEMS))


class Schema(unittest.TestCase):
    def test_valid(self):
        L.validate_claim(claim("c-1"), OPTS)

    def test_bad_item(self):
        with self.assertRaises(L.SchemaError):
            L.validate_claim(claim("c-1", item="cost.unknown"), OPTS)

    def test_bad_fact_key(self):
        with self.assertRaises(L.SchemaError):
            L.validate_claim(claim("c-1", key="Runtime V2 Seoul"), OPTS)

    def test_long_quote(self):
        with self.assertRaises(L.SchemaError):
            L.validate_claim(claim("c-1", quote="x" * 201), OPTS)

    def test_source(self):
        L.validate_source({"src": "s-1", "url": "https://a.b", "title": "t", "grade": "A", "checked": "2026-12-01"})
        with self.assertRaises(L.SchemaError):
            L.validate_source({"src": "s-1", "url": "a.b", "title": "t", "grade": "A", "checked": "2026-12-01"})


class Quote(unittest.TestCase):
    page = "Amazon Bedrock AgentCore Runtime is now  available in the\nAsia Pacific (Seoul) Region. It’s great."

    def test_found_ignores_space_case_quotes(self):
        self.assertTrue(L.quote_found("runtime is now available in the asia pacific (seoul) region", self.page))
        self.assertTrue(L.quote_found("It's great.", self.page))

    def test_not_found_when_summary_overreaches(self):
        self.assertFalse(L.quote_found("weekly stable release cadence continues", self.page))
        self.assertFalse(L.quote_found("", self.page))


class Decide(unittest.TestCase):
    def test_new_option(self):
        r = L.decide(claim("c-2", option="SageMaker AI"), [], OPTS)
        self.assertEqual((r["outcome"], r["new_status"], r["human"]), ("new_option", "unmapped", True))

    def test_add_new_key(self):
        r = L.decide(claim("c-2", key="s3files.mount"), [claim("c-1")], OPTS)
        self.assertEqual((r["outcome"], r["human"]), ("add", True))

    def test_confirm_same_value(self):
        r = L.decide(claim("c-2", eff="2026-11-20"), [claim("c-1")], OPTS)
        self.assertEqual((r["outcome"], r["human"]), ("confirm", False))

    def test_update_newer_same_grade(self):
        r = L.decide(claim("c-2", value="기본값", eff="2026-12-15"), [claim("c-1")], OPTS)
        self.assertEqual((r["outcome"], r["supersede"], r["new_status"]), ("update", ["c-1"], "current"))

    def test_update_newer_higher_grade(self):
        r = L.decide(claim("c-2", value="기본값", eff="2026-11-10", grade="A"), [claim("c-1", grade="B")], OPTS)
        self.assertEqual(r["outcome"], "update")

    def test_weak_update_lower_grade(self):
        r = L.decide(claim("c-2", value="기본값", eff="2026-12-31", grade="B"), [claim("c-1")], OPTS)
        self.assertEqual((r["outcome"], r["new_status"], r["conflict_with"]), ("weak_update", "conflict", ["c-1"]))

    def test_conflict_same_window_same_grade(self):
        r = L.decide(claim("c-2", value="미지원", eff="2026-11-20", publisher="블로그 B"),
                     [claim("c-1", publisher="AWS What's New")], OPTS)
        self.assertEqual((r["outcome"], r["conflict_with"], r["human"]), ("conflict", ["c-1"], True))

    def test_same_publisher_sequence_is_update(self):
        # GitHub 릴리스 1.2.15(10-12) → 1.2.20(11-05): 30일 안이어도 같은 발행처의 순서는 갱신
        r = L.decide(claim("c-2", value="1.2.20", eff="2026-11-05", publisher="GitHub"),
                     [claim("c-1", value="1.2.15", eff="2026-10-12", publisher="GitHub")], OPTS)
        self.assertEqual((r["outcome"], r["supersede"]), ("update", ["c-1"]))

    def test_same_day_different_value_is_conflict(self):
        r = L.decide(claim("c-2", value="미지원", eff="2026-11-01", publisher="GitHub"),
                     [claim("c-1", publisher="GitHub")], OPTS)
        self.assertEqual(r["outcome"], "conflict")

    def test_stale_arrival(self):
        r = L.decide(claim("c-2", value="프리뷰", eff="2026-06-01"), [claim("c-1")], OPTS)
        self.assertEqual((r["outcome"], r["new_status"], r["human"]), ("stale_arrival", "superseded", False))

    def test_descriptive_never_replaces(self):
        r = L.decide(claim("c-2", value=None, eff="2026-12-31"), [claim("c-1")], OPTS)
        self.assertEqual((r["outcome"], r["supersede"]), ("add", []))

    def test_reference_counts_as_b(self):
        # 참고용 A는 B로 본다 → A 주장보다 약해 약한 갱신
        r = L.decide(claim("c-2", value="기본값", eff="2026-12-31", reference=True), [claim("c-1")], OPTS)
        self.assertEqual(r["outcome"], "weak_update")

    def test_same_source_url_is_confirm(self):
        r = L.decide(claim("c-2", value=None, src_url="https://x/rel/0.4.44"), [claim("c-1", value=None, src_url="https://x/rel/0.4.44")], OPTS)
        self.assertEqual((r["outcome"], r["human"]), ("confirm", False))

    def test_list_values_order_free(self):
        r = L.decide(claim("c-2", value=["서울", "도쿄"]), [claim("c-1", value=["도쿄", "서울"])], OPTS)
        self.assertEqual(r["outcome"], "confirm")


class Apply(unittest.TestCase):
    def test_update_rows(self):
        r, rows = L.apply(claim("c-2", value="기본값", eff="2026-12-15"), [claim("c-1")], OPTS, dt.date(2026, 12, 15))
        self.assertEqual([(x["claim"], x["status"]) for x in rows], [("c-2", "current"), ("c-1", "superseded")])
        self.assertEqual(rows[1]["superseded_by"], "c-2")

    def test_conflict_marks_both(self):
        r, rows = L.apply(claim("c-2", value="미지원", eff="2026-11-20", publisher="B"), [claim("c-1", publisher="A")], OPTS)
        self.assertEqual({x["claim"]: x["status"] for x in rows}, {"c-2": "conflict", "c-1": "conflict"})

    def test_latest_wins(self):
        rows = [claim("c-1"), dict(claim("c-1"), status="superseded")]
        self.assertEqual(L.latest(rows, "claim")[0]["status"], "superseded")


class Cell(unittest.TestCase):
    def test_ceiling(self):
        self.assertEqual(L.ceiling([]), "〔미정〕")
        self.assertEqual(L.ceiling([claim("c-1", grade="B")]), "상 · 중 · 하")
        self.assertEqual(L.ceiling([claim("c-1", grade="C")]), "중 · 하")
        self.assertEqual(L.ceiling([claim("c-1", grade="D")]), "〔미정〕")
        self.assertEqual(L.ceiling([claim("c-1", status="superseded")]), "〔미정〕")

    def test_build_cell_orders_best_then_newest(self):
        cs = [claim("c-1", key="a", grade="B", eff="2026-12-01"), claim("c-2", key="b", eff="2026-10-01"),
              claim("c-3", key="c", eff="2026-11-01"), claim("c-4", key="d", status="conflict")]
        cell = L.build_cell("Amazon Bedrock AgentCore", "cust.network", cs)
        self.assertEqual(cell["current"], ["c-3", "c-2", "c-1"])
        self.assertEqual(cell["conflicts"], ["c-4"])
        self.assertEqual(cell["best_grade"], "A")

    def test_expired(self):
        today = dt.date(2026, 12, 2)
        self.assertTrue(L.is_expired(claim("c-1", published="2025-10-01"), today))           # AI 12개월
        self.assertFalse(L.is_expired(claim("c-1", published="2025-10-01", area="ETL오케스트레이션"), today))

    def test_event_never_expires(self):
        today = dt.date(2026, 12, 2)
        self.assertFalse(L.is_expired(claim("c-1", key="oss.ga", published="2025-10-17"), today))
        self.assertFalse(L.is_expired(claim("c-1", key="governance.foundation", published="2025-05-07"), today))
        self.assertFalse(L.is_expired(claim("c-1", key="repo.stars", published="2025-05-07", fact_type="event"), today))
        self.assertTrue(L.is_expired(claim("c-1", key="release.latest", published="2025-05-07"), today))
        self.assertEqual(L.fact_type(claim("c-1", key="v2.ga")), "event")
        self.assertEqual(L.fact_type(claim("c-1", key="garbage-collection")), "state")
        self.assertEqual(L.fact_type(claim("c-1", key="agentcore.ga-region-count")), "state")
        self.assertEqual(L.fact_type(claim("c-1", key="mwaa.first-version")), "event")
        self.assertEqual(L.fact_type(claim("c-1", key="gdc.semantic-ga")), "event")


class Summary(unittest.TestCase):
    cell = [claim("c-1", value="2026-11-12", statement="Runtime V2가 2026-11-12부터 서울 신규 기본값"),
            claim("c-2", key="price", value="$0.1276", statement="v2 vCPU-시간 $0.1276"),
            claim("c-3", key="old", status="superseded", value="프리뷰")]

    def test_pass(self):
        s = "Runtime V2는 2026-11-12부터 서울 기본값이다 [c-1]. vCPU-시간 $0.1276이다 [c-2]."
        self.assertEqual(L.check_summary(s, self.cell), [])

    def test_number_not_in_cited(self):
        s = "vCPU-시간 $0.09이다 [c-2]."
        self.assertTrue(any("$0.09" in p for p in L.check_summary(s, self.cell)))

    def test_cites_superseded(self):
        s = "예전에는 프리뷰였다 [c-3]."
        self.assertTrue(any("c-3" in p for p in L.check_summary(s, self.cell)))

    def test_uncited_generalization(self):
        s = "Runtime V2는 2026-11-12부터 서울 기본값이다 [c-1]. 릴리스마다 조치 필요 항목이 이어진다."
        self.assertTrue(any("인용 없는 문장" in p for p in L.check_summary(s, self.cell)))

    def test_uncited_allowed(self):
        s = "Runtime V2는 2026-11-12부터 서울 기본값이다 [c-1]. 이전에는 프리뷰였다. SLA 수치는 공개 자료에 없다."
        self.assertEqual(L.check_summary(s, self.cell), [])

    def test_model_id_dot_not_split(self):
        s = "다만 global. 프로필 모델 ID를 그대로 부른다 [c-1]."
        self.assertEqual([p for p in L.check_summary(s, self.cell) if "인용 없는" in p], [])

    def test_no_citation(self):
        self.assertIn("인용 없음", L.check_summary("서울에서 된다.", self.cell))


if __name__ == "__main__":
    unittest.main()
