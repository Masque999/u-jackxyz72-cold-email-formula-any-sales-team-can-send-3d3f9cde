import os

ENTRY = """COLD EMAIL — fill {{blanks}}, delete this line, send.

SUBJECT (pick one)
1. {{first_name}}, quick idea for {{company}}
2. Saw {{trigger}} at {{company}}
3. {{metric}} without {{usual_cost}}?
4. Worth a look, {{first_name}}?

Hi {{first_name}} — saw {{signal: hire, launch, or change at company}}. That usually brings {{pain}}.

{{product}} helps {{role/team}} {{measurable_outcome}} by {{plain_mechanism}}, without {{feared_friction}}. {{proof: similar customer + result + timeframe}}.

Open to 15 minutes on {{day}}? Reply “yes” and I’ll send two times — or name who owns {{area}} and I’ll go to them.

— {{sender}}, {{title}}

FOLLOW-UP (day 3, same thread)
Re: {{chosen_subject}}
Hi {{first_name}}, floating this up once. If {{pain}} isn’t a priority this quarter, reply “close” and I’ll drop it. If it is, I’ll bring one example matched to {{company}} — no deck.
— {{sender}}

FILL FAST: signal = true thing you saw; proof = one name, one result. No signal, no send."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8") as f:
        assert f.read() == ENTRY
    assert 1 <= len(ENTRY) <= 1000

if __name__ == "__main__":
    main()
