import json


def csv_to_records(text: str) -> list[dict]:
    lines = [line for line in text.splitlines() if line.strip()]
    if not lines:
        return []
    headers = [h.strip() for h in lines[0].split(",")]
    records = []
    for line in lines[1:]:
        values = [v.strip() for v in line.split(",")]
        records.append(dict(zip(headers, values)))
    return records


def _parse_yaml_value(raw: str):
    val = raw.strip()
    low = val.lower()
    if low in ("true", "yes"):
        return True
    if low in ("false", "no"):
        return False
    try:
        return int(val)
    except ValueError:
        pass
    try:
        return float(val.replace(",", "."))
    except ValueError:
        pass
    return val


def parse_settings(lines: list[str]) -> dict:
    result = {}
    current_list_key = None

    for line in lines:
        clean = line.split("#", 1)[0].strip()
        if not clean:
            continue

        if clean.startswith("-"):
            if current_list_key is not None:
                item_raw = clean[1:].strip()
                result[current_list_key].append(_parse_yaml_value(item_raw))
            continue

        if ":" in clean:
            key, val_part = clean.split(":", 1)
            key = key.strip()
            val_part = val_part.strip()
            if val_part == "":
                result[key] = []
                current_list_key = key
            else:
                result[key] = _parse_yaml_value(val_part)
                current_list_key = None

    return result


def merge_by_key(rows: list[dict], extra: dict, key: str = "id") -> list[dict]:
    merged = []
    for row in rows:
        lookup_val = row.get(key)
        if lookup_val is not None and lookup_val in extra:
            merged.append({**extra[lookup_val], **row})
        else:
            merged.append(dict(row))
    return merged


def records_to_json(records: list[dict]) -> str:
    return json.dumps(records, ensure_ascii=False, indent=2, sort_keys=True)
