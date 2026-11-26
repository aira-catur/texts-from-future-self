"""Texts From Your Future Self — one funny text message your future self sends you, under 200 characters. Must be funny by itself with no setup, voice of a real future self, fresh angle, every character used well. Pairwise house judge."""

import os

# Candidates: (text, laugh, voice, freshness, sharpness)
# Scores are 0-10 editorial ratings. Laugh is weighted highest in score().
CANDIDATES = [
    # Drafts
    ("hey it's future you. do NOT get the haircut in march. you look like a startled mushroom for 3 months and we still can't talk about it", 7, 8, 6, 7),
    ("future you here. the password is not your dog's name + 123. stop trying it. we locked the account. again.", 6, 8, 5, 6),
    ("it's me, you in 10 years. buy the cheaper shoes. the expensive ones hurt by tuesday and you wear them twice out of guilt", 6, 7, 6, 6),
    ("future self: water the plant on friday. not saturday. friday. it dies dramatically on saturday like it's making a point", 7, 8, 7, 7),
    ("hi from 2036. your knee makes that noise now because of the ladder incident. just hire someone. it's $40. HIRE SOMEONE", 8, 8, 7, 8),
    ("future you. don't lend dan the charger. you will never see it again and somehow you'll be the one who feels awkward asking", 6, 7, 5, 6),
    ("it's you, older. the leftovers are not fine on day 5. i know they smell fine. i am texting you from a place of great regret", 7, 8, 6, 7),
    ("future me to past me: stop googling the rash at 2am. it's the new laundry detergent. it was always the detergent", 7, 7, 6, 6),
    # Revision 1
    ("future you: do not 'just rest your eyes' on the couch at 9pm. you wake up at 3am, neck broken, tv asking if you're still watching. it knows you're not", 8, 9, 7, 8),
    ("hey, older you. that 'limited edition' thing in your cart? in 2 years it's in a drawer with 4 dead batteries and the manual you swore you'd read", 8, 8, 8, 8),
    ("it's future you. save the document. not in a minute. now. i can hear you saying 'it autosaves' and i need you to know how that sentence haunts us", 8, 9, 7, 9),
    ("future self warning: don't wave back at the neighbour until you're SURE he's waving at you. we think about the other thing weekly", 7, 8, 7, 7),
    # Revision 2 (final)
    ("future you: don't buy the air fryer 'for healthy meals.' in 3 years it's a $129 box that holds takeout menus and judges you every time you open the cupboard", 9, 9, 8, 9),
    ("hi, it's you at 47. stretch. that's it. that's the whole text. your back is begging me to send this and you haven't even done the thing yet that ruins it", 9, 9, 8, 8),
    ("future you here. in april you cut your own bangs at 1am because a video made it look easy. the video lied. put the scissors down, we have photos, it's bad", 9, 9, 9, 9),
    # Revision 3
    ("future you: don't agree to 'help move a couch' on sunday. it's 3 flights, no elevator, and somehow you end up holding the heavy end and apologising", 8, 9, 8, 8),
    ("future you: that '5 more minutes' nap at 6pm? you wake up at midnight fully dressed, one shoe off, phone at 2%, convinced it's morning. set the alarm. SET IT", 10, 9, 9, 9),
    # Revision 4 (coordinator additions)
    ("future you: buy the plunger BEFORE the party. that's the whole message. future you is still not over what happened with the bucket", 10, 10, 9, 9),
    ("future you: he does not 'just need time.' screenshot this, laminate it, tape it to the fridge — we have had this exact talk 4 times", 9, 9, 9, 8),
    ("future you: the 1am self-haircut before the wedding photos — just pay the barber. we have seen the photos. we ARE the photos", 9, 10, 8, 8),
]


def score(candidate):
    _text, laugh, voice, freshness, sharpness = candidate
    # Laugh dominates; voice, freshness, and sharpness break ties.
    return laugh * 4 + voice * 2 + freshness * 2 + sharpness * 1


def main():
    text = max(CANDIDATES, key=score)[0]
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"{len(text)} chars")
    print(text)


if __name__ == "__main__":
    main()
