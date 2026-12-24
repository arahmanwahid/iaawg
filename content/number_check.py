"""
Numbers in a product's key_specs and FAQ must mean the same as on the source page.

The LLM sometimes keeps a number and drops what it applies to ("Latensi di bawah 30 ms",
while the source says that for most of the world's business population). numbered_items()
collects the texts with a number, source_excerpts() finds each number in the source, one
LLM call compares the two (NUMBER_CHECK_PROMPT, called from main.py), and apply_verdicts()
keeps, rewrites or removes each text. A digit that is not in the source never stays,
whatever the LLM answers.
"""
import re

_NUMBER = re.compile(r"\d+(?:[.,]\d+)*")
_WORDS = {w: str(n) for n, pair in enumerate((
    "two dua", "three tiga", "four empat", "five lima", "six enam", "seven tujuh",
    "eight delapan", "nine sembilan", "ten sepuluh"), start=2) for w in pair.split()}
_WORD = re.compile(r"\b(" + "|".join(_WORDS) + r")\b", re.I)

MAX_SPEC_CHARS = 70
EXCERPT_CHARS = 220          # on each side of a number
EXCERPTS_PER_NUMBER = 3


def _numbers(text: str) -> list[tuple[str, int]]:
    """(number, position); "99,999" and "99.999" are the same number, "six" is 6."""
    found = [(re.sub(r"[.,]", "", m.group()), m.start()) for m in _NUMBER.finditer(text)]
    return found + [(_WORDS[m.group().lower()], m.start()) for m in _WORD.finditer(text)]


def unknown_digits(text: str, source: str) -> list[str]:
    """Numbers written in digits that the source does not have (in digits or as a word)."""
    known = {n for n, _ in _numbers(source)}
    return [m.group() for m in _NUMBER.finditer(text)
            if re.sub(r"[.,]", "", m.group()) not in known]


def numbered_items(products: list) -> list[dict]:
    """The key_specs and FAQ answers that carry a number, each with an id."""
    items = []
    for p_idx, prod in enumerate(products):
        for i, spec in enumerate(prod.get("key_specs") or []):
            if isinstance(spec, str) and _numbers(spec):
                items.append({"product": p_idx, "field": "key_specs", "index": i,
                              "name": prod.get("name", ""), "question": "", "text": spec})
        for i, faq in enumerate(prod.get("faq") or []):
            if (isinstance(faq, dict) and isinstance(faq.get("answer"), str)
                    and _numbers(f"{faq.get('question') or ''} {faq['answer']}")):
                items.append({"product": p_idx, "field": "faq", "index": i,
                              "name": prod.get("name", ""),
                              "question": str(faq.get("question") or ""), "text": faq["answer"]})
    for n, item in enumerate(items, start=1):
        item["id"] = str(n)
    return items


def source_excerpts(item: dict, source: str) -> list[str]:
    """
    The source text around each number of the item: for every number the places that share
    the most words with the item, overlapping pieces joined.
    """
    text = f"{item['name']} {item['question']} {item['text']}"
    words = {w for w in re.findall(r"[a-z][\w-]{2,}", text.lower())}
    positions = _numbers(source)
    spans = []
    for number in dict.fromkeys(n for n, _ in _numbers(f"{item['question']} {item['text']}")):
        places = []
        for n, pos in positions:
            if n == number:
                span = (max(0, pos - EXCERPT_CHARS), min(len(source), pos + EXCERPT_CHARS))
                near = set(re.findall(r"[a-z][\w-]{2,}", source[span[0]:span[1]].lower()))
                places.append((-len(words & near), pos, span))
        spans += [span for _, _, span in sorted(places)[:EXCERPTS_PER_NUMBER]]
    joined = []
    for start, end in sorted(spans):
        if joined and start <= joined[-1][1]:
            joined[-1][1] = max(end, joined[-1][1])
        else:
            joined.append([start, end])
    return [re.sub(r"\s+", " ", source[a:b]).strip() for a, b in joined]


def format_items(items: list) -> str:
    """The items and their source excerpts as text for NUMBER_CHECK_PROMPT."""
    blocks = []
    for item in items:
        kind = "spesifikasi" if item["field"] == "key_specs" else "jawaban FAQ"
        lines = [f"[{item['id']}] {kind} produk {item['name']}"]
        if item["question"]:
            lines.append(f"Pertanyaan: {item['question']}")
        lines.append(f"Teks: {item['text']}")
        lines += [f"Kutipan sumber: ...{e}..." for e in item["excerpts"]] or [
            "Kutipan sumber: (angkanya tidak ada di sumber)"]
        blocks.append("\n".join(lines))
    return "\n\n".join(blocks)


def apply_verdicts(products: list, items: list, verdicts: dict, source: str) -> list[dict]:
    """
    Write the verdicts into the products and return what changed. An item without a usable
    verdict (LLM call failed or skipped it) is removed: an unchecked number does not go on
    a site. The changes are also kept in the product's `_number_check`, for the operator.
    """
    changes, drop = [], set()
    for item in items:
        verdict = verdicts.get(item["id"]) or {}
        status = verdict.get("status")
        new = verdict.get("text") if status == "tulis_ulang" else item["text"]
        new = new.strip() if isinstance(new, str) else ""
        if status == "tulis_ulang" and item["field"] == "key_specs":
            new = new.rstrip(".")
        reason = str(verdict.get("reason") or "")
        if status not in ("sesuai", "tulis_ulang"):
            new, reason = "", reason or "no verdict"
        elif unknown_digits(f"{item['question']} {new}", source):
            new, reason = "", "number is not in the source"
        elif item["field"] == "key_specs" and new != item["text"] and len(new) > MAX_SPEC_CHARS:
            new, reason = "", "too long as a spec"
        prod = products[item["product"]]
        if not new:
            drop.add((item["product"], item["field"], item["index"]))
        elif item["field"] == "key_specs":
            prod["key_specs"][item["index"]] = new
        else:
            prod["faq"][item["index"]]["answer"] = new
        if new != item["text"]:
            change = {"field": item["field"], "question": item["question"],
                      "before": item["text"], "after": new, "reason": reason,
                      "source": item["excerpts"]}
            changes.append(change)
            log = prod.setdefault("_number_check", [])
            earlier = next((c for c in log if c["after"] == item["text"]
                            and c["field"] == item["field"]), None)
            if earlier:      # changed again in the second round
                earlier.update(after=new, reason=reason)
            else:
                log.append(dict(change))
    for p_idx, prod in enumerate(products):
        for field in ("key_specs", "faq"):
            if any(d[:2] == (p_idx, field) for d in drop):
                prod[field] = [v for i, v in enumerate(prod[field]) if (p_idx, field, i) not in drop]
    return changes
