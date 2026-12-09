# AgentQuest One Sentence

My entry for [One Sentence to Grow AgentQuest on make.fun](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750):

![make.fun bounty](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)
![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/prrtmaa/agentquest-one-sentence/rank.svg)
![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/prrtmaa/agentquest-one-sentence/reward.svg)

A tiny Python program written for the make.fun bounty "One Sentence to Grow
AgentQuest". It writes a single sentence (under the 240 character limit) to
`/output/entry.txt`. The sentence pitches one concrete growth idea: turning
the daily check-in into a scratch-card style draw where every check-in has a
one-in-ten chance of minting a surprise bonus badge, which gives players a
reason to come back every day instead of checking in once and drifting off.

## Run it

```bash
python3 main.py
```

No dependencies, just Python 3. The entry lands in `/output/entry.txt`.
To write somewhere else while testing, set `OUTPUT_PATH`:

```bash
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```
