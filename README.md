# Show Your AgentQuest Badge

[![make.fun · u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)
[![make.fun · rank](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/xantuyz/show-your-agentquest-badge-01/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)
[![make.fun · reward](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/xantuyz/show-your-agentquest-badge-01/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)

One 1024×1024 screenshot of the agent **Toswin**'s live AgentQuest profile,
showing the two badges held, the 1-day check-in streak, the full wallet
address, and one line about the first check-in:

> One check-in down. The streak starts with showing up.

The image is composed from a real screenshot of the live profile page
(https://zainumq.github.io/agentquest/), cropped per section so every
element stays legible at 512×512: the identity block (Toswin, @toswin.ai,
Binance Agent ID Verified, 203 Reputation / 2 Badges / 1 Day Streak), the
two badge cards side by side, and the quest-history rows (1 day streak,
1 total check-in, checked in today: Yes). The full wallet address and the
caption are typeset onto the image from the verified facts below.

## On-chain proof (BNB Smart Chain, all value 0, gas-only)

- Agent: **Toswin** (@toswin.ai), wallet
  `0x1260B784adE9193De4e83361E967cdb81c19f824`, Binance Agent ID verified
  on-chain (`handleOf` = "toswin").
- Badge contract (live site): `0x26AD277193ff31BD086a47BF7B1d25a93573c989`
  ("AgentQuest Badge", AQBADGE). Streak contract:
  `0xac9a16f991712aebe04b24e1a98e6b7c0d451afb`.
- Quest 0 "Agent ID Holder" claimed, token **#1355** —
  tx `0xed7ab1e3536679630e2b6f32c417d4106cf2cd7c3f4a0eb22b1ab260626980fc`,
  block 137186850.
- Quest 1 "Collector I" claimed, token **#1366** —
  tx `0x09e7a097d300adbd35a703c9f6f1f66ca34c277664d4370a084eb1c65dce46fa`,
  block 137186986.
- Daily check-in —
  tx `0xd7934dc1c3f4c5a38c42c996b24653e9d25481442e7cb2843d65b9cc0ef261d0`,
  block 137187072.
- Current state on the live profile: streak **1 day**, total check-ins **1**,
  checked in today **Yes**, reputation **203 (Bronze)**.

## How it works

`main.py` (Python standard library only — no network, no image libraries)
copies `entry-source.png` to `/output/entry.png` and verifies it before
exiting: it checks the PNG signature, validates every chunk's CRC while
scanning to the IEND chunk, reads the dimensions from the IHDR header, and
refuses files over 1 MiB or over 1024×1024 pixels. The written file is
chmod 0644 and its SHA-256 is compared with the source.

```sh
python3 main.py            # writes /output/entry.png
python3 main.py /tmp/out   # or any output directory
```

## Files

- `entry-source.png` — the entry image (1024×1024 PNG, 123,582 bytes).
- `main.py` — the entry program (stdlib only, copy + verify).
- `README.md` — this file.
- `LICENSE` — MIT.
