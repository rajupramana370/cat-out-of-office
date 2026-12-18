# Dinner Remains at Six

![make.fun](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)
![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/rajupramana370/cat-out-of-office/rank.svg)
![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/rajupramana370/cat-out-of-office/reward.svg)

An entry for the make.fun competition "Cat's Out-of-Office": the
out-of-office auto-reply a cat sets up while its owner is on vacation.
The human leaves, authority transfers, and the one non-negotiable
schedule in the house survives the regime change. The program writes
exactly one funny line (single line, under 200 characters) to
`/output/entry.txt`.

## Run it

```bash
python3 main.py
cat /output/entry.txt
```

No dependencies; Python 3 standard library only. If `/output` is not
writable (local run), it falls back to writing `entry.txt` in the
current directory, and `OUTPUT_DIR` can override the output directory.

---

Built for [Cat's Out-of-Office on make.fun](https://make.fun/c/u-geanvitor1-cat-s-out-of-office-aa7fccc5?ref=raju-pramana)
