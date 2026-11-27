---
aliases: [NOR, notice of readiness, WIBON, berth charter, port charter]
tags:
  - "#freight/contracts"
date-added: "2026-11-27"
---

# Notice of Readiness

## Definition

The notice of readiness (NOR) is the master's formal message that the ship has arrived and is ready to load or discharge. A valid NOR starts the laytime clock, usually 6 hours after tender or when the ship is all fast at the berth, whichever comes first. It is valid only if 3 things hold: **where** (the ship is at the place the charter names), **ready** (tanks, holds, papers and free pratique in order) and **when** (inside the laycan and at an allowed time). If any 1 fails, the NOR does not count and the clock does not start.

## Why it matters

The NOR decides who pays for waiting. The ship side wants the clock to start early, the cargo side late. A trader sits in the middle with 2 contracts, the charter party upstream and the sale contract downstream, and pays leakage whenever the 2 treat the same NOR differently.

## Concrete example with real numbers

A ship waits 3 days at anchor for a berth. Demurrage is 30,000 $ a day and laytime is already used up.

| Charter | Does the NOR from anchor count? | Who carries the 3 days |
|---|---|---|
| Berth charter, no WIBON | No, the right place is the berth | Owner: 0 $ to the charterer |
| Berth charter with WIBON | Yes, for congestion (not weather) | Charterer: 90,000 $ |
| Port charter | Yes, anywhere in the port | Charterer: 90,000 $ |

The trap for a trader: a port charter with the owner and a berth charter with the buyer. The trader pays the owner 90,000 $ and recovers 0 from the buyer.

A second check: laytime 36 hours, 52 hours used, 24,000 $ a day. 16 hours over is 16 / 24 = 2/3 of a day, so 16,000 $.

## Key mechanics and formulas

- Clock start = min(NOR tender + 6 hours, all fast), for a valid NOR.
- Demurrage = (hours used − laytime hours) / 24 × daily rate. Always finish in dollars, not hours.
- WIBON (whether in berth or not) lets a berth charter's NOR be tendered from anchor. Operators want it in; cargo owners want it out.
- Shifting from anchor to berth usually does not count; some delays count at half rate; once on demurrage, always on demurrage.
- Invalid NOR: the clock starts from a new valid NOR, or from when loading or discharge begins.
- NOR accepted under protest keeps the operation moving while reserving the right to dispute validity.
- The statement of facts (SOF), the hour by hour port log signed by agent, master and terminal, is the evidence for every claim.
- Time bars (often 60 to 90 days) differ between contracts; mismatched deadlines are a classic leakage source. An early notice of claim with an estimate protects it.

## Prerequisites

- [[Laytime, Demurrage and Despatch]]
- [[Charter Party]]
- [[Voyage Charter]]

## Related concepts

- [[Port Congestion and Waiting Time]]: the main reason a NOR's validity becomes worth money.
- [[Bill of Lading]]: missing documents also burn laytime.
- [[Incoterms]]: decide who charters, and so who faces the owner's clock.
- [[TC In and TC Out]]: an operator chartering in sets laytime terms on the voyages it sells out.

## Common misconceptions

- "Laytime starts when the ship arrives." It starts from a valid NOR, plus the notice time.
- "A NOR valid under the charter party is valid everywhere." The sale contract can be stricter, for example counting only from the berth; then the owner's clock runs and the buyer's does not.
- "Tanks failing inspection only delays loading." It makes the NOR invalid, so the time before the new NOR is lost to the ship side.

## Sources

- Worked cases from lessons of 18 and 19 November 2026 (lessons 1.7 and 6.3).
- BIMCO, Laytime Definitions for Charter Parties 2013.
