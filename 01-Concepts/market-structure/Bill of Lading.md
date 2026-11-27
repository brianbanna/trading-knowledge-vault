---
aliases: [B/L, bill of lading, letter of indemnity, LOI, document of title]
tags:
  - "#physical-trading/contracts"
date-added: "2026-11-27"
---

# Bill of Lading

## Definition

The bill of lading (B/L) is the document the ship issues when cargo is loaded. It does 3 jobs at once: a receipt for the cargo (quantity and apparent condition), evidence of the contract of carriage, and a document of title. The third job is the one that matters to a trader: whoever holds the original B/L controls the cargo, and the master releases it only against that original. Think of a cloakroom ticket.

When the original cannot reach the discharge port in time, the cargo is released against a letter of indemnity (LOI): a promise to cover the owner for any loss caused by delivering without the original.

## Why it matters

The B/L moves forward with ownership and payment, seller to trader to buyer, usually through banks, and banks often hold it as security until they are paid. Paper moves slower than ships, so on most voyages the ship arrives first. Waiting for the original costs laytime and then demurrage; discharging against an LOI swaps that certain cost for a credit risk on whoever signs the indemnity. Deciding which to take is a commercial and credit decision, not paperwork.

## Concrete example with real numbers

A trader buys 1m bbl of crude FOB, charters a VLCC and sells CFR to a refiner. The cargo is worth about 92m $ (1m bbl at 92 $/bbl). The ship reaches the discharge port while the original B/L is still with a bank in London. Demurrage is 40,000 $ a day.

- **Wait:** 5 days after laytime ends costs 5 × 40,000 = 200,000 $, paid by the trader as charterer. The trader recovers it from the buyer only if the paper delay sat in the buyer's part of the chain.
- **Discharge against LOIs:** the buyer signs an LOI to the trader, the trader signs the same LOI to the owner, the oil comes off at once.
  - Normal case: the buyer has paid, the original arrives 10 days later, goes back up the chain and the LOIs are cancelled. No demurrage, no loss.
  - Bad case: the trader's bank holds the original as security, the buyer took the oil and never paid. The bank claims the cargo from the owner; the owner claims under the trader's LOI; the trader claims under the buyer's LOI. If the buyer is insolvent, the trader carries up to the full 92m $.

So the LOI turns 200,000 $ of certain demurrage into a small probability of a 92m $ credit loss. That is why large LOIs are often countersigned by a bank.

## Key mechanics and formulas

- Direction: the B/L flows forward (seller, trader, buyer) with title and money. The LOI flows backward, from the party that wants the cargo early to the party taking the risk of releasing it (buyer, trader, owner). Each party can only claim from its own contract counterparty.
- The owner insists on an LOI because its P&I cover usually excludes delivery without the original B/L.
- Cost of waiting = max(0, waiting hours − remaining laytime) / 24 × demurrage rate.
- Credit exposure under an LOI ≈ cargo value × probability the indemnifier cannot pay.
- Clean vs claused: a B/L noting damage or shortage is claused, and banks under a letter of credit usually refuse it.
- A port change after loading also needs an LOI, because the B/L names the original discharge port.
- Warranty of title, the seller's promise that the goods are his to sell, sits in the sale contract, not in the B/L or the LOI.

## Prerequisites

- [[Voyage Charter]]
- [[Laytime, Demurrage and Despatch]]
- [[Incoterms]]

## Related concepts

- [[Letter of Credit]]: the bank pays against documents, and the B/L is the key one.
- [[Notice of Readiness]]: starts the clock that waiting for documents runs down.
- [[Counterparty Risk]]: an LOI is an unsecured credit exposure.
- [[Charter Party]]
- [[Three Transformations]]: the space trade only pays if the cargo can be delivered.

## Common misconceptions

- "The LOI should follow the B/L forward." It runs backward: it comes from whoever asks for the favour, toward whoever takes the risk.
- "An LOI is a formality." It is unsecured credit on the signer for the full cargo value until the original is returned.
- "Whoever has the oil owns it." Title follows the original B/L; delivering to the wrong holder makes the owner liable.

## Sources

- Worked chain and numbers from lessons of 18 November 2026 (lesson 1.7).
- BIMCO, standard LOI wording for delivery without production of the original bill of lading.
- Trafigura, Commodities Demystified, on trade finance and documents (pages to cite at lesson 1.7).
