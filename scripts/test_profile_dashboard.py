import unittest
from datetime import date,timedelta
from xml.etree import ElementTree as ET
from profile_dashboard import Calendar, chart, profile_summary, stats, window

END=date(2026,12,7)
DAYS=[END-timedelta(days=364-i) for i in range(365)]

def fixture(pairs):
    return ''.join(f'<td id="contribution-day-component-{i}" data-date="{d}" data-level="4"></td>'
                   f'<tool-tip for="contribution-day-component-{i}">{n or "No"} contributions on a day.</tool-tip>'
                   for i,(d,n) in enumerate(pairs))

class DashboardTests(unittest.TestCase):
    def test_counts_not_levels(self):
        html=fixture([(DAYS[0],0),(DAYS[1],29)])
        self.assertEqual(Calendar(html).counts(), {DAYS[0]:0,DAYS[1]:29})

    def test_merges_calendar_ranges_without_overwriting_dates(self):
        first=fixture(zip(DAYS[:-1], [3]*364))
        second=fixture([(DAYS[-2],4),(DAYS[-1],8)])
        ds, ns=window([first, second],END)
        self.assertEqual((len(ds),ns[-2:],sum(ns)), (365,[3,8],1100))

    def test_missing_days_fail_closed(self):
        with self.assertRaises(ValueError):
            window([fixture(zip(DAYS[1:],[0]*364))],END)

    def test_rolling_window_and_aggregates(self):
        m=stats([0]*358+[1,2,3,4,5,6,7])
        self.assertEqual((m["annual"],m["active"],m["last_30"],m["mean_7"]),(28,7,28,4))
        self.assertEqual(m["rolling_7"][-2], 3)

    def test_zero_data_chart_and_extended_lookback_scale(self):
        zero=chart(DAYS,[0]*365)
        self.assertEqual(zero,chart(DAYS,[0]*365))
        self.assertEqual(ET.fromstring(zero).tag,"{http://www.w3.org/2000/svg}svg")
        data=[0]*365
        data[-31]=700
        root=ET.fromstring(chart(DAYS,data))
        line=next(i for i in root if i.tag.endswith("polyline"))
        self.assertTrue(all(190<=float(p.split(",")[1])<=295 for p in line.attrib["points"].split()))

    def test_profile_summary_layouts_and_known_total(self):
        data=[0]*5+[2]*360
        for compact in (False,True):
            svg=profile_summary(DAYS,data,"example",compact)
            root=ET.fromstring(svg)
            self.assertEqual(root.attrib["width"],"438" if compact else "880")
            self.assertIn("720 contributions",svg)
            self.assertIn("twelve equal 30-day buckets",svg)
            self.assertIn("Dec 07",svg)

if __name__=="__main__":
    unittest.main()
