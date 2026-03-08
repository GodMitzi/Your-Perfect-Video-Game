"""
Game matching algorithm - maps quiz answers to FreeToGame API parameters.
FreeToGame: category, platform, tags (dot-separated for filter endpoint).
"""

from quiz_data import QUIZ_QUESTIONS


def process_quiz_answers(answers: list[tuple[int, int]]) -> tuple[dict, list[str]]:
    """
    Process the list of (question_index, option_index) answers.
    Returns (api_params, match_reasons) for the FreeToGame query and embed.
    """
    category = ""
    platform = "all"
    tags = []
    match_reasons = []

    for q_idx, opt_idx in answers:
        if q_idx >= len(QUIZ_QUESTIONS):
            continue
        q = QUIZ_QUESTIONS[q_idx]
        opts = q.get("options", [])
        if opt_idx >= len(opts):
            continue
        opt = opts[opt_idx]

        if "category" in opt and opt["category"]:
            category = opt["category"]
            match_reasons.append(f"matches your genre preference: **{category}**")

        if "platform" in opt and opt["platform"]:
            platform = opt["platform"]
            plat_names = {"pc": "PC", "browser": "Browser", "all": "All platforms"}
            match_reasons.append(f"available on **{plat_names.get(platform, platform)}**")

        if "tags_ftg" in opt and opt["tags_ftg"]:
            for t in str(opt["tags_ftg"]).split(","):
                t = t.strip().lower().replace(" ", "-")
                if t and t not in tags:
                    tags.append(t)
                    match_reasons.append(f"matches your preference for **{t.replace('-', ' ')}**")

        reason_text = opt.get("text", "")
        if reason_text and q["id"] in ["genre", "playstyle", "social", "setting", "mood"]:
            if not any(reason_text in r for r in match_reasons):
                match_reasons.append(f"based on your choice: **{reason_text}**")

    seen = set()
    unique_tags = []
    for t in tags:
        if t and t not in seen:
            seen.add(t)
            unique_tags.append(t)

    api_params = {
        "category": category,
        "platform": platform,
        "tags": unique_tags,
    }
    return api_params, match_reasons[:5]
