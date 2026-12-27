# Counts the joints that two blind checkers marked, with and without the skill.
import json, pathlib, re
H = pathlib.Path(__file__).parent
key = json.load(open(H / "key.json"))
names = {"c1-novel": "Novel, two plot lines", "c2-documentary": "Documentary", "c3-edit": "Video edit", "c4-emails": "Email series"}
for who in ["opus", "sonnet"]:
    text = (H / f"{who}.txt").read_text()
    joints = {L: j.split() for L, j in re.findall(r"^([A-H]): ([ABTM ]+?) \|", text, re.M)}
    cut = {L: [n for n in c.split(", ") if n != "0"] for L, c in re.findall(r"^([A-H]): .*removable: ([\d, ]+)$", text, re.M)}
    assert len(joints) == 8 and all(len(j) == 7 for j in joints.values())
    print(f"\n{who}: joints marked 'and then', out of 7")
    total = {"none": 0, "skill": 0}; beats = {"none": 0, "skill": 0}
    for brief, name in names.items():
        row = {}
        for L, (arm, b) in key.items():
            if b == brief:
                row[arm] = joints[L].count("A"); total[arm] += row[arm]; beats[arm] += len(cut[L])
        print(f"  {name:24} without {row['none']}   with {row['skill']}")
    print(f"  {'Total':24} without {total['none']}   with {total['skill']}   (of 28)")
    print(f"  Beats that could go: without {beats['none']}, with {beats['skill']}")
    easier = [key[w][0] for w in re.findall(r"^[A-H]/[A-H]: ([A-H])$", text, re.M)]
    print(f"  Easier to retell: with the skill {easier.count('skill')}, without {easier.count('none')}")
