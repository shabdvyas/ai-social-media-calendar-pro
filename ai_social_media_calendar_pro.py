"""AI Social Media Content Calendar Pro - platform-wise weekly content plan."""
from collections import Counter
from datetime import date, timedelta

PLATFORMS = {
    "Instagram": {"best_time": "7:00 PM", "formats": ["Reel", "Carousel", "Story"],
                  "hashtags": 8, "cadence_days": [0, 2, 4, 6]},
    "LinkedIn": {"best_time": "9:00 AM", "formats": ["Text Post", "Document", "Poll"],
                 "hashtags": 3, "cadence_days": [0, 2, 4]},
    "YouTube": {"best_time": "6:00 PM", "formats": ["Short", "Tutorial"],
                "hashtags": 5, "cadence_days": [1, 4]},
    "X (Twitter)": {"best_time": "8:30 AM", "formats": ["Thread", "Single Post"],
                    "hashtags": 2, "cadence_days": [0, 1, 2, 3, 4]},
}

PILLARS = {
    "AI Tools": ["5 AI tools that save 2 hours a day", "I built a chatbot in Python - demo",
                 "AI myth vs reality", "Prompt of the week"],
    "Behind the Scenes": ["How I built my portfolio website", "My desk setup tour",
                          "A bug that took me 3 hours", "Week in my life as a student dev"],
    "Tutorials": ["Python tip: list comprehensions", "Make a QR generator in 10 lines",
                  "Git basics for beginners", "Automate boring tasks with Python"],
    "Community": ["Ask me anything about AI", "Poll: Python or JavaScript?",
                  "Shoutout to a creator I admire", "Your questions, answered"],
}

HOOKS = ["Stop scrolling -", "Nobody tells you this:", "I tried it so you don't have to:",
         "Day 1 of building in public:", "Save this for later:"]


def build_calendar(start, days=7, niche="AI Tools"):
    plan, counters = [], Counter()
    pillar_names = list(PILLARS)
    for offset in range(days):
        day = start + timedelta(days=offset)
        for platform, cfg in PLATFORMS.items():
            if day.weekday() not in cfg["cadence_days"]:
                continue
            pillar = niche if counters[platform] % 2 == 0 else pillar_names[(offset + counters[platform]) % len(pillar_names)]
            ideas = PILLARS[pillar]
            idea = ideas[counters[(platform, pillar)] % len(ideas)]
            fmt = cfg["formats"][counters[platform] % len(cfg["formats"])]
            hook = HOOKS[(offset + counters[platform]) % len(HOOKS)]
            plan.append({"date": day, "platform": platform, "time": cfg["best_time"],
                         "format": fmt, "pillar": pillar, "idea": idea,
                         "hook": hook, "hashtags": cfg["hashtags"]})
            counters[platform] += 1
            counters[(platform, pillar)] += 1
    return sorted(plan, key=lambda p: (p["date"], p["platform"]))


def main():
    start = date(2026, 12, 14)  # a Monday
    plan = build_calendar(start, days=7)
    print("AI Social Media Content Calendar Pro - week of", start.isoformat())
    current = None
    for post in plan:
        if post["date"] != current:
            current = post["date"]
            print(f"\n{current.strftime('%A %d %b %Y')}")
        print(f"  {post['time']:<8} {post['platform']:<12} {post['format']:<10} "
              f"[{post['pillar']}] {post['hook']} {post['idea']} (#{post['hashtags']} tags)")
    counts = Counter(p["platform"] for p in plan)
    print("\nWeekly totals:", ", ".join(f"{k}: {v}" for k, v in sorted(counts.items())))
    print("Total posts planned:", len(plan))
    print("Tip: batch-film all Reels/Shorts on Sunday, schedule the rest.")


if __name__ == "__main__":
    main()
