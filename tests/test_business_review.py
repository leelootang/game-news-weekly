"""Business-value rules, collection evidence and historical compatibility."""
import json
import sys
import unittest
from pathlib import Path
from datetime import date
from tempfile import TemporaryDirectory
from unittest.mock import patch
from subprocess import CompletedProcess

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "scripts"), str(ROOT / "skills/game-industry-report/scripts"),
                str(ROOT / "collectors")]
import industry_timing as timing
import extract_report_inputs as extract
import cubox


class BusinessReview(unittest.TestCase):
    def setUp(self):
        self.row = dict(candidate_id="C", section="industry_news", decision="include",
                        scores={"event": 2}, event_assessment={"kind": "market_data", "basis": "渠道数据"},
                        business_impact="直播渠道成交", decision_relevance="评估新增销售渠道",
                        result_scope="product", result_linkage="direct",
                        promotion_assessment=dict(qualified=True, kind="unconventional_practice_result"))
        self.doc = dict(business_review_version="business_value_v1", people_review={},
                        industry_promotion_version="evidence_promotion_v1", decisions=[self.row])

    def check(self, inputs=None):
        return timing.validate_business(self.doc, inputs or {}, "2026-12-24")

    def test_onsite_rewards_not_market_data(self):
        self.row.update(title="云顶之弈与符文战场共用奖券", result_scope="onsite",
                        event_assessment=dict(kind="ordinary_activity", basis="跨场报名"))
        self.assertEqual(len(self.check()), 2)
        self.row.update(decision="exclude", scores={"event": 0}, promotion_assessment={})
        self.assertFalse(self.check())

    def test_cross_product_conversion(self):
        self.row.update(business_impact="跨产品转化率对照", result_linkage="measured_relationship",
                        promotion_assessment=dict(qualified=True, kind="quantified_relationship"))
        self.assertFalse(self.check())

    def test_live_commerce_direct_result(self):
        self.assertFalse(self.check())

    def test_demo_and_sales_coexistence(self):
        self.row.update(business_impact="撤下 Demo 后销量300万", result_linkage="coexistence")
        self.assertTrue(self.check())
        self.row["promotion_assessment"]["qualified"] = False
        self.assertFalse(self.check())

    def test_dual_review(self):
        inputs = {"S1": {"section": "ai_trends", "text": "天美姚远演讲及制作人复盘"}}
        self.assertTrue(self.check(inputs))
        self.doc["people_review"]["S1"] = dict(industry="无新经营披露", deep="有研发取舍")
        self.assertFalse(self.check(inputs))

    def test_historical_cutoff(self):
        self.assertFalse(timing.validate_business({}, {}, "2026-12-23"))
        self.assertTrue(timing.validate_business({}, {}, "2026-12-24"))

    def test_empty_cli_output_is_not_a_confirmed_zero(self):
        with patch("cubox.subprocess.run", return_value=CompletedProcess([], 0, "", "")):
            with self.assertRaises(RuntimeError):
                cubox.run_cli_json(Path("cli"), [])

    def test_empty_source_evidence(self):
        with TemporaryDirectory() as tmp:
            day = date(2026, 12, 23)
            folder = Path(tmp) / "news_data/_collector_runs" / str(day)
            folder.mkdir(parents=True)
            rows = [dict(collector=name, section="deep_analysis", status=status,
                         in_window_article_count=0, stdout=log) for name, status, log in [
                ("a", "ok", ""), ("b", "failed", ""), ("c", "ok", "parsed 20 items in-window=0")]]
            (folder / "run_summary.json").write_text(json.dumps(dict(results=rows)), encoding="utf8")
            audit = extract.source_review(Path(tmp), [], day, day)
            self.assertEqual([x["state"] for x in audit["sources"]], ["unverified", "failed", "window_zero"])


class GcoresReview(unittest.IsolatedAsyncioTestCase):
    async def test_ready_links_without_network_idle(self):
        from datetime import datetime
        from unittest.mock import AsyncMock
        import gcores
        page = AsyncMock()
        page.evaluate.return_value = [
            {"href": "/articles/1", "text": "news\n2026-12-23"},
            {"href": "/articles/2", "text": "older\n2026-12-22"}]
        items = await gcores.collect_news_items(page, datetime(2026, 12, 23),
                                                datetime(2026, 12, 24), 1)
        self.assertEqual([item.news_id for item in items], ["1"])
        page.wait_for_load_state.assert_not_awaited()
        page.evaluate.return_value = []
        with self.assertRaises(RuntimeError):
            await gcores.collect_news_items(page, datetime(2026, 12, 23), datetime(2026, 12, 24), 1)

    async def test_detail_excludes_previous_day(self):
        from datetime import datetime
        from unittest.mock import AsyncMock
        import gcores
        ctx = AsyncMock()
        ctx.new_page.return_value.evaluate.return_value = {"published": "2026-12-22 22:22:44"}
        item = gcores.NewsItem("1", "https://www.gcores.com/articles/1", "title", datetime(2026, 12, 23))
        with TemporaryDirectory() as tmp, patch.object(gcores, "write_article_record") as save:
            result = await gcores.save_article_pdf(ctx, item, Path(tmp), {},
                                                   datetime(2026, 12, 23), datetime(2026, 12, 24))
            self.assertIsNone(result)
            save.assert_not_called()
