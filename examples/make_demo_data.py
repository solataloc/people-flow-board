"""Generate the demo dataset consumed by the dashboard.

Everything here is invented: the company, the people, the headcount series and the
job-posting counts. The point of the repo is the board and its data contract, not
the numbers.

Run from the repo root:

    python examples/make_demo_data.py

Writes data/personnel_data.js and data/jobs_data.js as ``window.X = {...}`` files so
the dashboard can load them with a plain <script> tag and no build step.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

COMPANY = "Northlight Medical"
TICKER = "NLMX"

SNAPSHOT = {
    "as_of": "2026-06-30",
    "total": 812,
    "departments": [
        {"name": "销售与市场", "count": 402, "pct": 49.5, "derived": False},
        {"name": "制造与供应链", "count": 214, "pct": 26.4, "derived": False},
        {"name": "研发", "count": 96, "pct": 11.8, "derived": False},
        {"name": "临床与注册", "count": 58, "pct": 7.1, "derived": False},
        {"name": "财务与行政", "count": 42, "pct": 5.2, "derived": True},
    ],
    "source_url": "#demo-snapshot",
    "note": "示例数据，非真实披露",
}

HEADCOUNT = [
    {"year": 2020, "total": 388, "departments": {"executive": 5, "finance": 9, "sales": 201, "rd": 38, "mfg": 135}, "rd_expense": 11.2},
    {"year": 2021, "total": 452, "departments": {"executive": 5, "finance": 10, "sales": 236, "rd": 45, "mfg": 156}, "rd_expense": 13.6},
    {"year": 2022, "total": 541, "departments": {"executive": 6, "finance": 12, "sales": 288, "rd": 54, "mfg": 181}, "rd_expense": 16.4},
    {"year": 2023, "total": 623, "departments": {"executive": 6, "finance": 13, "sales": 331, "rd": 62, "mfg": 211}, "rd_expense": 19.8},
    {"year": 2024, "total": 702, "departments": {"executive": 6, "finance": 14, "sales": 372, "rd": 74, "mfg": 236}, "rd_expense": 23.1},
    {"year": 2025, "total": 768, "departments": {"executive": 7, "finance": 15, "sales": 396, "rd": 86, "mfg": 264}, "rd_expense": 25.9},
    {"year": 2026, "total": 812, "departments": {"executive": 7, "finance": 16, "sales": 402, "rd": 96, "mfg": 291}, "rd_expense": 28.6},
]

# Two calibres for the same quantity, kept side by side on purpose: a number read
# straight off a filing, and a number derived from the department mix. The board
# must never collapse them into one figure.
EFFICIENCY = {
    "rd_headcount": {
        "confirmed": 96,
        "confirmed_year": 2026,
        "alt_headcount": 91,
        "confirmed_note": "研发章节直接披露的研发人员数",
        "alt_note": "员工分布表口径，含部分临床工程岗位",
    },
    "rd_expense": {"expense_m": 28.6, "pct_revenue": 13.7},
    "sales": {
        "expense_m": 62.5,
        "pct_revenue": 30.0,
        "headcount_estimated": 402,
        "ratio_pct": 49.5,
        "estimated_note": "按销售与市场人员占比 × 员工总数估算",
        "headcount_confirmed": 388,
        "headcount_confirmed_note": "上一年度分部门表直接披露",
    },
    "per_capita_revenue": {"value_k": 256.6, "total_headcount": 812, "note": "营收 208.4M ÷ 员工 812 人"},
    "source": "示例披露文件 · 合成数据",
}

RD = {
    "headcount_trend": [
        {"year": 2020, "count": 38},
        {"year": 2021, "count": 45},
        {"year": 2022, "count": 54},
        {"year": 2023, "count": 62},
        {"year": 2024, "count": 74},
        {"year": 2025, "count": 86},
        {"year": 2026, "count": 96},
    ],
    "ratio_trend": [
        {"year": 2020, "ratio": 9.8},
        {"year": 2021, "ratio": 10.0},
        {"year": 2022, "ratio": 10.0},
        {"year": 2023, "ratio": 10.0},
        {"year": 2024, "ratio": 10.5},
        {"year": 2025, "ratio": 11.2},
        {"year": 2026, "ratio": 11.8},
    ],
    "expense_trend": [
        {"year": 2020, "expense": 11.2},
        {"year": 2021, "expense": 13.6},
        {"year": 2022, "expense": 16.4},
        {"year": 2023, "expense": 19.8},
        {"year": 2024, "expense": 23.1},
        {"year": 2025, "expense": 25.9},
        {"year": 2026, "expense": 28.6},
    ],
    "note": "示例序列，用于演示图上单位与派生标记",
}

EVENTS = [
    {
        "id": 1,
        "name": "Daniel Verhoeven",
        "type": "join",
        "level": "M",
        "from": None,
        "to": None,
        "dept": "任命 Chief Executive Officer",
        "date": "2026-04-02",
        "sources": ["Demo filing 2026-04-02"],
        "source_url": "#demo-event-1",
        "conf": 1.0,
        "highlight": True,
        "note": "示例文本：董事会任命新任首席执行官，接替过渡期安排。",
        "background": "示例背景：20 年医疗器械行业经历，曾任两家上市设备公司运营负责人。",
        "roles": [
            {"label": "某设备公司 首席运营官", "org": "某设备公司", "title": "首席运营官", "period": "2016-2022", "value": "运营"},
            {"label": "某诊断公司 亚太区负责人", "org": "某诊断公司", "title": "亚太区负责人", "period": "2012-2016", "value": "商业化"},
        ],
    },
    {
        "id": 2,
        "name": "Maya Lindqvist",
        "type": "join",
        "level": "M",
        "from": None,
        "to": None,
        "dept": "任命 Chief Financial Officer",
        "date": "2026-03-18",
        "sources": ["Demo filing 2026-03-18"],
        "source_url": "#demo-event-2",
        "conf": 1.0,
        "highlight": False,
        "note": "示例文本：财务负责人到任，此前为外部审计合伙人。",
        "background": "示例背景：审计与资本市场经验，主导过两次跨境融资。",
        "roles": [
            {"label": "某会计师事务所 合伙人", "org": "某会计师事务所", "title": "合伙人", "period": "2013-2026", "value": "财务"}
        ],
    },
    {
        "id": 3,
        "name": "Tomas Arriaga",
        "type": "leave",
        "level": "M",
        "from": None,
        "to": None,
        "dept": "离任 Chief Commercial Officer",
        "date": "2026-02-27",
        "sources": ["Demo filing 2026-02-27"],
        "source_url": "#demo-event-3",
        "conf": 0.9,
        "highlight": True,
        "note": "示例文本：商业化负责人离任，职责暂由首席执行官代管。",
        "background": "示例背景：任职 6 年，负责欧洲与亚太渠道建设。",
        "roles": [
            {"label": "某耗材公司 销售副总裁", "org": "某耗材公司", "title": "销售副总裁", "period": "2014-2020", "value": "商业化"}
        ],
    },
    {
        "id": 4,
        "name": "Hana Sakamoto",
        "type": "join",
        "level": "M",
        "from": None,
        "to": None,
        "dept": "任命 VP, Regulatory Affairs",
        "date": "2025-11-05",
        "sources": ["Demo filing 2025-11-05"],
        "source_url": "#demo-event-4",
        "conf": 1.0,
        "highlight": False,
        "note": "示例文本：注册事务负责人到任。",
        "background": "示例背景：亚太区三类器械注册经验，主导过 40 余项注册申报。",
        "roles": [
            {"label": "某器械公司 注册总监", "org": "某器械公司", "title": "注册总监", "period": "2015-2025", "value": "注册"}
        ],
    },
    {
        "id": 5,
        "name": "Priya Raghunathan",
        "type": "leave",
        "level": "M",
        "from": None,
        "to": None,
        "dept": "离任 VP, Research",
        "date": "2025-08-14",
        "sources": ["Demo filing 2025-08-14"],
        "source_url": "#demo-event-5",
        "conf": 0.8,
        "highlight": False,
        "note": "示例文本：研发负责人离任，提示置信度较低，未获二次来源确认。",
        "background": "示例背景：生物医学工程背景，负责能量平台基础研究。",
        "roles": [
            {"label": "某研究院 高级研究员", "org": "某研究院", "title": "高级研究员", "period": "2011-2018", "value": "研发"}
        ],
    },
    {
        "id": 6,
        "name": "Elias Brandt",
        "type": "join",
        "level": "M",
        "from": None,
        "to": None,
        "dept": "任命 Chief Operating Officer",
        "date": "2025-05-06",
        "sources": ["Demo filing 2025-05-06"],
        "source_url": "#demo-event-6",
        "conf": 1.0,
        "highlight": True,
        "note": "示例文本：首席运营官到任，负责制造与供应链。",
        "background": "示例背景：全球供应链与精益生产背景，管理过三地工厂。",
        "roles": [
            {"label": "某工业集团 制造总监", "org": "某工业集团", "title": "制造总监", "period": "2013-2025", "value": "运营"}
        ],
    },
]

PERSONNEL = {
    "meta": {
        "company": COMPANY,
        "ticker": TICKER,
        "source": "合成示例数据（非真实披露）",
        "generated": "2026-07-01T00:00:00",
        "generator": "examples/make_demo_data.py",
    },
    "snapshot": SNAPSHOT,
    "headcount_trend": HEADCOUNT,
    "rd": RD,
    "efficiency": EFFICIENCY,
    "events": EVENTS,
}

JOBS = {
    "meta": {"company": COMPANY, "source": "合成示例数据（非真实披露）", "generated": "2026-07-01T00:00:00"},
    "sources": [
        {"name": "Demo Job Board", "url": "#demo-jobs-1", "note": "示例来源"},
        {"name": "Demo Careers Page", "url": "#demo-jobs-2", "note": "示例来源"},
    ],
    "job_postings_trend": [
        {"year": 2022, "count": 11, "derived": False, "note": "示例"},
        {"year": 2023, "count": 9, "derived": False, "note": "示例"},
        {"year": 2024, "count": 14, "derived": False, "note": "示例"},
        {"year": 2025, "count": 12, "derived": True, "note": "示例：按季度均值派生"},
    ],
    "current": {
        "total": 12,
        "as_of": "2026-06-30",
        "by_type": {"研发": 4, "销售": 5, "制造": 2, "职能": 1},
        "rd_jobs": 4,
        "rd_jobs_note": "示例",
        "last_check_note": "示例数据",
    },
    "employee_flow": {"hired_6m": 63, "departed_6m": 19, "net_6m": 44},
    "employee_count_cross": [
        {"source": "示例披露（年报）", "count": 812, "year": 2026},
        {"source": "示例招聘平台估算", "count": 798, "year": 2026},
    ],
    "note": "示例数据，用于演示岗位趋势与派生标记",
}


def write(name: str, variable: str, payload: dict) -> None:
    DATA.mkdir(parents=True, exist_ok=True)
    body = json.dumps(payload, ensure_ascii=False, indent=2)
    (DATA / name).write_text(f"window.{variable} = {body};\n", encoding="utf-8")
    print(f"wrote data/{name}")


if __name__ == "__main__":
    write("personnel_data.js", "PERSONNEL_DATA", PERSONNEL)
    write("jobs_data.js", "JOBS_DATA", JOBS)
