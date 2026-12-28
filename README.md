# Exam Prep Growth Kit

Free tools and a playbook for **practitioners who built their own exam-prep product**: the nurse with a CCRN app, the psychologist with an EPPP question bank, the PA with a PANCE course, the lawyer who tutors for the bar.

You already have the thing big prep brands can't copy: you've sat the exam and you practise the profession. What you usually don't have is a way in front of the people your candidates trust. This kit is about that.

- [`rating_gap.py`](rating_gap.py): see where your app stands on the App Store for your exam, in one command.
- [`referral-partners.md`](referral-partners.md): who candidates trust for each exam, and the public directories where you can find those people.
- [`outreach-templates.md`](outreach-templates.md): three short emails to program leads and educators, written to be answered.

Made by [Kingdom of Kumar](https://www.kingdomofkumar.com), a two-person GTM engineering team. MIT licensed. Use any of it.

## How do you market an exam prep app you built yourself?

Go where candidates already take advice, at the moment they commit to the exam. For most licensing and board exams that is not social media. It's a short list of people: program directors, clinical educators, internship and residency training directors, academic success staff and supervisors. A candidate who hears "this one was written by someone who passed and practises" from one of them is worth a hundred ad clicks.

The playbook in three steps:

1. **Find the moment.** Candidates buy prep when the exam becomes real: final semester, booking a test date, starting a residency or a new-grad year. Write down the month your buyers hit that moment.
2. **Find the gatekeepers.** For your exam, list the 3 or 4 roles that advise candidates at that moment. [`referral-partners.md`](referral-partners.md) has a starting map and the public directories that list them.
3. **Give before you ask.** Offer each gatekeeper something they can hand a whole cohort without endorsing a paid product: a free diagnostic quiz, a one-page study plan, a sample set. Your product earns the trust; the free piece earns the introduction.

## Why your app has four ratings (and how to get the next fifty)

Run the rating gap check:

```bash
python3 rating_gap.py "CCRN" --mine "Your App Name"
```

In the categories we checked in November 2026 the median app had under 20 ratings (18 for PANCE, 6 for EPPP), and many of the listings come from template app studios that publish dozens of near-identical apps. Ratings follow two things you control:

- **Ask at the high point.** Prompt for a rating right after a candidate scores well on a practice exam or passes a section, not on first launch.
- **Ask the passers.** People who just passed are your happiest users. A one-line email after their exam date ("Did you pass? Tell the next nurse.") outperforms any in-app prompt.

## What we found sending 277 cold emails to founders

We're a small GTM team, and in November 2026 we emailed 277 founders. Practitioner founders of exam-prep products replied at about 8% (5 of 64). Other founders replied at about 2% (4 of 174). Founders hiring for a repeatable role replied at 0% (0 of 39). Both clear "yes" replies came from practitioners who built exam prep themselves. Full write-up: [We sent 277 cold emails to founders. Only one kind said yes](https://www.kingdomofkumar.com/blog/cold-email-reply-rate-by-founder-type).

## More

- [How to market an exam prep app when you're the clinician who built it](https://www.kingdomofkumar.com/blog/how-to-market-an-exam-prep-app)
- [Who board-exam candidates trust: referral partners for an exam prep product](https://www.kingdomofkumar.com/blog/exam-prep-referral-partners)
- [How to market an NCLEX prep product when you built it yourself](https://www.kingdomofkumar.com/blog/how-to-market-a-nclex-prep-product) ("NCLEX": 47 apps, median 181 ratings, 11 under 10, 14 Dec 2026)
- [How to market a PANCE prep product when you built it yourself](https://www.kingdomofkumar.com/blog/how-to-market-a-pance-prep-product) ("PANCE": 30 apps, median 9.5 ratings, 15 under 10, 28 Dec 2026)

## Beyond exams

The same playbook for experts who built a tool in their own field.

| Field | Who built it | Guide | Rating gap search (date) |
|---|---|---|---|
| Physical therapy | Physios who built rehab and exercise apps | [How to market a physical therapy tool when you're the physio who built it](https://www.kingdomofkumar.com/blog/how-to-market-a-physical-therapy-tool-you-built) | "physical therapy exercise": 44 apps, median 7 ratings, 26 under 10 (30 Nov 2026) |
| Law | Lawyers who built legal tools | [How to market a legal tool when you're the lawyer who built it](https://www.kingdomofkumar.com/blog/how-to-market-a-legal-tool-you-built) | "legal research": 23 apps, median 2 ratings, 18 under 10 (21 Dec 2026) |

Pull requests welcome, especially new exams and directories for `referral-partners.md`.
