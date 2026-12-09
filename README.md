# The Funniest Thing Your Phone Would Say

[![Bounty](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/arsalive-dot/funniest-thing-phone-would-say/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/arsalive-dot/funniest-thing-phone-would-say/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef?utm_source=github&utm_medium=readme&utm_campaign=makefun)

An entry for the [make.fun](https://make.fun) bounty
**"The Funniest Thing Your Phone Would Say"** — the funniest line a phone
could say if it could talk, written in the phone's own voice.

## The line

> I've watched you type "I'm on my way" from your couch seventeen times
> this week while eating chips, and each time I had to lie to your friends
> with a straight face and full bars.

## How it works

`main.py` (Python 3, standard library only) writes that one line to
`/output/entry.txt` — atomically, via a temporary file and `os.replace`,
with mode `0644`. Running it is deterministic: the same 178 characters,
byte for byte, every time.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
