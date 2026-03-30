def apply_governance(chunks, filters):
    filtered = []

    # 🔹 Module/Submodule filter
    for c in chunks:
        if filters.get("module") and c["module"] != filters["module"]:
            continue
        if filters.get("submodule") and c["submodule"] != filters["submodule"]:
            continue
        filtered.append(c)

    # 🔹 Approved-first (unless status=all)
    status_mode = filters.get("status", "Approved")
    if status_mode != "all":
        approved = [c for c in filtered if c.get("status") == "Approved"]
        if approved:
            filtered = approved
        else:
            filtered = []

    if not filtered:
        return []

    # 🔹 Latest-first (per title)
    latest_flag = filters.get("latest", True)
    if latest_flag:
        latest_map = {}
        for c in filtered:
            title = c["title"]
            if title not in latest_map or c["effective_date"] > latest_map[title]["effective_date"]:
                latest_map[title] = c
        filtered = list(latest_map.values())

    return filtered