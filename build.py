# -*- coding: utf-8 -*-
"""概念データ(data/domainN.py)から4択問題を生成し、app_template.html に埋め込んで
dist/cissp-quiz.html (単一ファイルアプリ) を出力する。"""
import importlib.util, json, random, sys
from pathlib import Path

ROOT = Path(__file__).parent

def load_domain(n):
    spec = importlib.util.spec_from_file_location(f"domain{n}", ROOT / "data" / f"domain{n}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def gen_questions():
    questions = []
    for d in range(1, 9):
        mod = load_domain(d)
        concepts = mod.CONCEPTS
        hand = getattr(mod, "HAND", [])
        rng = random.Random(1000 + d)  # 再現性のため固定シード
        terms = [c[0] for c in concepts]
        defs = [c[1] for c in concepts]

        for i, (term, definition, expl) in enumerate(concepts):
            # 形式A: 用語 → 説明
            others = [j for j in range(len(concepts)) if j != i]
            picks = rng.sample(others, 3)
            choices = [definition] + [defs[j] for j in picks]
            questions.append({
                "id": f"{d}-{i}a",
                "d": d,
                "q": f"「{term}」の説明として最も適切なものはどれか。",
                "c": choices,
                "a": 0,
                "e": f"【{term}】{definition}。\n{expl}",
            })
            # 形式B: 説明 → 用語
            picks2 = rng.sample(others, 3)
            choices2 = [term] + [terms[j] for j in picks2]
            questions.append({
                "id": f"{d}-{i}b",
                "d": d,
                "q": f"次の説明に該当する用語・概念はどれか。\n\n「{definition}」",
                "c": choices2,
                "a": 0,
                "e": f"【{term}】{expl}",
            })

        for i, h in enumerate(hand):
            questions.append({
                "id": f"{d}-h{i}",
                "d": d,
                "q": h["q"],
                "c": h["choices"],
                "a": h["answer"],
                "e": h["expl"],
            })
    return questions

def validate(questions):
    ids = set()
    for q in questions:
        assert q["id"] not in ids, f"duplicate id {q['id']}"
        ids.add(q["id"])
        assert len(q["c"]) == 4, f"{q['id']}: choices != 4"
        assert 0 <= q["a"] < 4
        assert len(set(q["c"])) == 4, f"{q['id']}: duplicate choices: {q['c']}"
        assert q["q"] and q["e"]

def main():
    questions = gen_questions()
    validate(questions)
    per_domain = {}
    for q in questions:
        per_domain[q["d"]] = per_domain.get(q["d"], 0) + 1

    template = (ROOT / "app_template.html").read_text(encoding="utf-8")
    payload = json.dumps(questions, ensure_ascii=False, separators=(",", ":"))
    html = template.replace("/*__QUESTIONS__*/[]", payload)
    out = ROOT / "dist"
    out.mkdir(exist_ok=True)
    (out / "cissp-quiz.html").write_text(html, encoding="utf-8")
    # Vercelデプロイ用 (config.js を置くとクラウド同期モードになる)
    deploy = ROOT / "deploy"
    deploy.mkdir(exist_ok=True)
    (deploy / "index.html").write_text(html, encoding="utf-8")

    print(f"total questions: {len(questions)}")
    for d in sorted(per_domain):
        print(f"  domain {d}: {per_domain[d]}")
    print(f"output: {out / 'cissp-quiz.html'} ({(out/'cissp-quiz.html').stat().st_size//1024} KB)")

if __name__ == "__main__":
    main()
