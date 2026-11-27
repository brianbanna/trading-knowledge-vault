# Vault Index

Generated: 2026-11-27 from github.com/brianbanna/trading-knowledge-vault at 8f14b36
Total notes: 396 (392 concept notes, 4 case cards), plus 13 index pages
Cargill notes: 0. The vault is public and holds generic concepts only.

Counts by group:
- Market structure: 80
- Pricing and valuation: 66
- Microstructure: 26
- Risk: 24
- Macro: 23
- Quantitative: 28
- Freight and shipping: 32
- Instruments: 41
- Markets: 6
- Strategies: 22
- People and firms: 4
- Data and indicators: 16
- Infrastructure: 24
- Cases: 4

Counts by hub (a note can sit in more than 1): Quant and Risk 96, Microstructure, Execution and Infrastructure 77, Energy 61, Macro, FX, Rates and Equities 56, Metals 40, Freight and Shipping 28, Agriculture and Softs 26, Physical Trading 8, no hub 4
Added since the 2026-11-27 index (9): 2020 Floating Storage; Average Price Settlement; Bill of Lading; FFA Settlement and Rolls; Hedge Ratio; Incoterms; Notice of Readiness; Squeeze and Corner; Worldscale

---

## Market structure (80)

- 0DTE — Options that expire the same trading day, now near 50% of SPX volume, where dealer gamma hedging drives intraday moves that leak into FX and commodities
- Arbitrageur — Trader who buys the cheap leg and sells the dear leg of a mispricing, enforcing the law of one price across futures curves and FX cross rates
- Arrival Price — The mid price at the instant an order is submitted, the primary benchmark for execution quality measured as implementation shortfall against the fill
- Ask — The higher side of a two way quote, the price you pay to buy immediately; ask depth shows how much size you can lift before price runs away
- Assignment — The obligation forced on a short option holder when the buyer exercises, turning collected premium into a live position with margin calls and pin risk
- Backwardation Squeeze — LME physical tightness that drives cash above the 3 month forward, forcing shorts who cannot source metal into unbounded loss buybacks, as in the 2022 nickel spike
- Basis Point — 0.01%, the standard unit for quoting rate moves, swap spreads, and yield differentials; misreading it as a full percent is a 100x error
- Bid — The lower side of a two way quote, the price you receive when selling immediately; bids vanish fast on bad news, worsening fills for sellers who wait
- Big Figure — The round number handle of an FX rate that dealers omit when quoting, and a psychological level where option barriers and stop clusters concentrate
- Bill of Lading — Receipt, contract of carriage and document of title for a cargo; when the original lags the ship, release against an LOI swaps certain demurrage for credit risk on the signer
- Cable — Desk slang for GBP/USD, named after the 1866 transatlantic telegraph cable, driven by Bank of England policy and UK political risk
- Cancel — Withdrawing a resting order before it fills, where the round trip latency window leaves it exposed to being picked off on a stale quote
- Cancelled Warrants — LME warrants flagged for withdrawal, a leading indicator of physical metal demand; a high cancellation ratio signals shrinking deliverable supply and squeeze risk
- Cash Settlement — Settling a derivatives position by exchanging the cash difference against a reference index instead of physical delivery, which opens markets to financial traders but adds basis risk
- Cathode — The 99.99% pure refined copper deliverable on the LME, where regional premiums above the benchmark reveal where metal is tight and arb flows redirect supply
- Central Limit Order Book — The centralized book matching all buy and sell orders by price time priority, the foundation of exchange price discovery; FX has no consolidated equivalent
- Concentrate — The intermediate ore product that must be smelted into refined metal, whose tightness leads refined copper prices by 3 to 6 months through TC/RC signals
- Cross Pairs — Currency pairs with no USD leg, isolating the bilateral relationship between two economies; useful for relative exporter views like AUD/CAD or NOK/SEK
- Currency Pair — The fundamental FX unit quoting a base currency in units of a quote currency; every trade simultaneously buys the base and sells the quote
- Dark Pool — A private venue where orders stay hidden until they match, cutting market impact and front running on large flows at the cost of uncertain, often partial fills
- Delivery — The physical settlement of expiring futures that forces convergence to spot via arbitrage; the April 2020 negative WTI print came from delivery gridlock at Cushing
- ECN — Anonymous central limit order book matching interbank FX without a dealer; EBS and Reuters Matching set the benchmark spot price feeding every other venue
- EM Currencies — Developing economy currencies paying 5 to 15 points of carry above USD to compensate for devaluation, intervention, and capital control risk; often traded via NDFs
- Exercise — The buyer's act of invoking an option to transact at the strike; American versus European style sets when, and residual time value governs whether to exercise early or sell
- Expiration — The day a derivative dies, forcing delivery, cash settlement, or a roll; roll cost or gain is set by contango versus backwardation on the curve
- Expiry Pinning — Spot gravitates toward a large option strike near expiry as dealers hedging long gamma buy dips and sell rallies; the magnet vanishes once options roll off
- Fiber — Desk slang for EUR/USD, the most traded pair at roughly 23% of turnover; its moves drive the dollar index and every dollar priced commodity
- Fill — The execution of an order defined by price, quantity, and timestamp; partial fills and slippage make fill quality a core measure of execution performance
- Flat — Holding no position, an active choice to carry no risk, often taken before binary events like NFP or OPEC and at desk handover
- FOK — Fill or Kill order demanding the full size execute at once or cancel entirely; used for spread legs and hedges where a partial fill creates naked risk
- Force Majeure — Contract clause voiding a delivery obligation when extraordinary events make performance impossible; it removes contracted supply instantly, tightening prompt spreads while the flat price barely moves
- Forward Contract — Private OTC agreement to trade an asset at a set price on a future date, fully customizable but carrying bilateral credit risk and settling at maturity
- Front Month — The nearest expiring active futures contract, most liquid and tightest, where physical tightness shows first; the M1 minus M2 spread reads near term supply and demand
- Futures Contract — Standardized exchange traded agreement cleared through a clearinghouse with daily mark to market and posted margin; the backbone of commodity price discovery and hedging
- FX Market Hours — The 24/5 rotation through Sydney, Tokyo, London, and New York sessions; liquidity peaks in the London New York overlap, driving spreads and slippage by hour
- FX Swap — Simultaneous spot exchange plus a reversing forward, packaged as one trade; the largest FX instrument by turnover, used for funding not direction and priced in swap points
- G10 Currencies — The 10 most liquid developed market currencies forming 45 pairs and 80% of FX turnover; the default universe for systematic carry, momentum, and value strategies
- Grains — CBOT agricultural futures in corn, wheat, soybeans, and rice; seasonal and WASDE driven, where weather shocks in key regions can trigger 30 to 50% rallies
- Hard Commodities — Mined or extracted resources like energy and metals with long supply lead times and indefinite storage; delayed supply response drives multi year boom and bust cycles
- Incoterms — Delivery terms that set who charters, where risk passes and who insures; buy FOB and sell delivered means short freight until the ship is fixed
- Internalization — Dealers crossing opposing client orders on their own book instead of hedging externally, capturing the full spread risk free; top FX banks internalize 60 to 80% of spot, shrinking public price discovery
- IOC — Immediate or Cancel order that fills whatever liquidity is available now and discards the rest, never resting on the book; the default aggressor type for taking depth without revealing total size
- Last Look — The dealer's right to reject a client trade within a 50 to 200 ms window after submission; a free option on client flow and one of the largest hidden costs in FX execution
- Limit Order — An order setting the worst acceptable price that guarantees price but not fill, resting in the book until executed; trades slippage for opportunity cost and provides the liquidity market makers earn spread on
- Lit Venue — A trading venue where all resting orders are publicly visible in the order book, giving full price transparency but leaking intent on large orders; CME, ICE, LME, and FX ECNs are lit
- LME Prompt Date — The LME structure where every business day out to 3 months is a separate tradeable date rather than a monthly expiry, enabling granular Cash to 3M and Tom/Next spread trades on physical tightness
- Long — Owning an asset to profit from a price rise; in FX every long is automatically short the quote currency, and crowded longs cascade via stop losses
- Major Pairs — The 7 USD versus G10 pairs (EUR/USD, USD/JPY, GBP/USD and others) that dominate FX turnover with the tightest spreads and deepest books; the starting universe for systematic FX and USD macro views
- Mark to Market — Revaluing a position at the current price rather than entry, settled daily on futures with cash credited or debited from margin; the mechanism that stops credit risk accumulating and triggers margin calls
- Market Order — An order executing immediately at the best available price, guaranteeing fill but not price and sweeping deeper levels on size; the tool when speed of exit matters more than slippage cost
- Matching Engine — The exchange software pairing orders by price time or pro rata priority in microseconds; its queue rules and fairness mechanisms (speed bumps, batch auctions) directly determine fill quality and strategy edge
- Multi Dealer Platform — An electronic venue (FXGO, 360T, FXall) where multiple banks stream competing bilateral quotes the client compares and picks; competitive tension tightens spreads but pricing is client specific by flow toxicity
- NDF — A cash settled FX forward paying the rate difference in USD instead of delivering a restricted EM currency; the primary hedge and carry access for CNY, KRW, INR, and BRL under capital controls
- Notional — The face value of a trade on which PnL, margin, and risk are calculated, not cash exchanged; it scales every risk metric and is the root of most fat finger sizing errors
- Open Interest — The stock of futures or option contracts still open, distinct from volume; read with price direction it reveals whether a move carries new conviction or is just short covering and position unwinding
- Option — A contract granting the right but not obligation to buy (call) or sell (put) at a strike, with capped premium loss and asymmetric payoff; the instrument for hedging one direction and trading volatility
- Partial Fill — When only part of an order executes and the remainder works on, leaving a half hedge plus a chase, wait, or cancel decision; routine even in EUR/USD and the norm in thin far dated contracts
- Pip — The smallest standard FX price increment, 0.0001 for most pairs and 0.01 for JPY, the universal unit for spreads, stops, and PnL whose dollar value varies by pair and position size
- Platts Window — The 30 minute daily Market on Close where physical houses submit public bids and offers that set Dated Brent and other benchmarks underpinning trillions in contracts; a real time read on physical tightness
- PnL — Profit and loss, realized plus unrealized; the daily scorecard driving risk limits, capital allocation, and trader compensation
- Position — Your current holding by instrument, direction, and size; the state that generates PnL as prices move
- Realized PnL — Locked in profit or loss from closed trades; the permanent, bonus and tax relevant measure of performance
- Refinery Utilization — Throughput as a percent of operable capacity; links crude demand to product supply and drives crack and calendar spread moves
- Short — Owing an asset to profit from a price fall; unlimited downside makes shorts more prone to blowups than longs
- Single Dealer Platform — A bank's proprietary FX venue streaming tailored prices with last look; handles 60 to 70 percent of spot volume with hidden execution costs
- Soft Commodities — Grown tropical crops with biological supply lag; weather and disease shocks trend for years and resist mean reversion
- Sources of Trading House Edge — Competition squeezes each physical spread to the marginal house's cost; a house keeps its own cost advantage, which comes from assets, contracts, information and balance sheet, not from a better model
- Speculator — Non commercial trader taking price risk for profit with no physical exposure; supplies the liquidity that lets hedgers offload risk
- Spot Rate — Current price for immediate (T+2) currency exchange; the anchor from which forwards, swaps, and options are priced
- Squeeze and Corner — Shorts who cannot find deliverable supply pay up in the front spread; a corner engineers this and usually fails on rule changes, new supply or collateral calls
- Stop Loss — Order that converts to a market order at a set level to cap trade losses; gaps can breach the intended limit
- Swap — OTC fixed for floating cash exchange over a commodity index; a strip of forwards and the primary custom hedging tool for producers
- Tank Tops — Crude storage near full capacity forcing shut ins and deep discounts; the condition behind April 2020's negative WTI print
- Three Transformations — A physical trader changes a commodity in space, time or quality and is paid by the location, calendar or quality spread, each capped by the cost of the transformation
- Tick — Smallest price increment an instrument can move; sets the minimum spread and, times contract size, the dollar PnL per tick
- Trading Taxonomy — A trading seat is a point on 8 orthogonal axes such as capital, decision, and liquidity, not a single label like prop versus discretionary
- Turnaround Season — Scheduled spring and fall refinery maintenance that cuts crude runs; predictable in timing, variable in magnitude, traded via calendar spreads
- Unrealized PnL — Mark to market profit on open positions; changes every tick, consumes margin, and triggers calls when a position goes offside
- Volume — Count of contracts traded in a session; a flow measure that confirms conviction behind a price move, unlike open interest which counts live positions
- Warrant — LME document of title to a warehouse metal lot; cancellations signal physical buyers pulling metal and anchor futures prices to the physical market

## Pricing and valuation (66)

- API Gravity — Inverted density scale for crude where higher means lighter oil; drives refined product yield, refinery fit, and grade price differentials
- ATM — Option strike set at the forward rate, carrying maximum time value and zero intrinsic; the headline vol that anchors the entire FX surface
- Average Price Settlement — Cargoes price on benchmark averages over pricing windows; hedging each pricing day as it fixes keeps the differential and leaves basis, timing and margin calls
- Backwardation — Downward sloping curve where deferred delivery trades below nearby, signaling tight near term supply and paying long positions positive roll yield
- Backwardation Roll Gain — Profit from rolling a long future when the front sits above the deferred; a persistent commodity carry return that mirrors FX carry
- Barrier Option — Exotic whose payoff switches on or off when spot touches a level (knock in or knock out); cheaper than a vanilla and the dominant FX exotic flow
- Basis — Difference between 2 reference prices, usually spot minus futures or across locations and grades; the raw material of every relative value trade
- Butterfly — Average 25 delta wing vol minus ATM vol, measuring smile curvature; a volga trade that prices tail risk and widens ahead of binary events
- Call Option — Right to buy at a fixed strike for a premium; the buyer risks only the premium for convex upside while a naked writer faces unbounded loss
- Carry Cross Asset — Systematic factor harvesting the yield of high over low assets across FX, rates, commodities, and equities; positive on average but exposed to correlated crash unwinds
- Carry Trade — Borrow a low rate currency to fund a higher rate one and pocket the differential; profitable on average, subject to violent unwinds when risk aversion spikes
- Cash to 3 Month Spread — LME cash minus 3 month forward, the single most important gauge of base metal physical tightness and a leading indicator for flat price direction
- CFD Crude — Weekly spread between Dated Brent and front month Brent futures; the most sensitive real time read on physical crude tightness, not a retail FX CFD
- Contango — Upward sloping forward curve where deferred futures trade above nearer ones; passive longs bleed negative roll yield rolling up the curve
- Contango Carry Metals — Rent, insurance, and financing cost that caps LME contango width; when contango exceeds carry, a cash and carry arb pulls the spread back
- Contango Roll Cost — Loss from rolling a long future when deferred sits above nearby; the hidden drag that makes commodity ETFs bleed even as spot rises
- Convenience Yield — Non monetary benefit of holding physical inventory, inferred from the spot futures gap; it spikes on supply scarcity and drives backwardation
- Cost of Carry — Total holding cost of storage, insurance, and financing minus convenience yield linking spot to futures; position versus full carry starts every calendar spread
- Covered Interest Parity — No arbitrage law pinning FX forwards to the rate differential; persistent post 2008 violations create the cross currency basis hedgers pay
- Crop Year — The 12 month marketing window starting at harvest that organizes WASDE balance sheets and defines old crop versus new crop spreads
- Cross Currency Basis — Deviation of FX swap pricing from covered interest parity; persistently negative versus USD, it is the true cost of dollar hedging and a funding stress gauge
- Crude Quality — Density and sulfur content define each crude grade, setting refinery economics and the tradeable quality differentials between light sweet and heavy sour
- Dated Brent — Spot assessment for physical North Sea BFOET cargoes loading 10 to 25 days out; it anchors most global crude formulas, with the CFD spread signaling physical tightness
- Digital Option — All or nothing option paying a fixed amount if spot finishes past the strike; the simple payoff hides extreme near expiry gamma and unhedgeable pin risk
- EFS — Brent futures minus Dubai swaps, the spread linking Atlantic and Asian crude benchmarks that governs when East to West arbitrage cargoes flow
- Equilibrium Price — The supply demand balancing level every mean reversion trade targets; a moving anchor whose structural shifts are the biggest risk to reversion bets
- Floating Storage — Storing crude on tankers when contango exceeds charter plus financing; both a contango profit strategy and an AIS trackable leading indicator of oversupply
- Forward Curve — The strip of futures prices across all delivery dates; the market's pricing of time and the substrate for every commodity relative value trade
- Forward Points — Pips added to spot to build the FX forward rate from the interest rate differential; they are the carry a hedger or carry trader pays or receives
- Full Carry — The widest contango a curve can hold before cash and carry arbitrage closes it: spot plus storage, insurance and financing, with 0 convenience yield
- Geopolitical Repricing Sequence — Oil shocks reprice in a fixed order of vol, skew, flat price, then curve; reading the sequence separates real disruption from headline noise and times the trade
- GOFO — Gold dollar swap rate equal to the dollar rate minus the gold lease rate; rare negative readings signal extreme physical gold scarcity and mark turning points
- Gold Silver Ratio — Gold price divided by silver, the classic precious metals relative value metric; readings above 80 favor a long silver short gold reversion over 6 to 18 months
- Harvest Pressure — Forced selling in the harvest window as farmers short of bin space sell to elevators, which hedge the grain by shorting futures; it widens basis and depresses the nearby contract
- Interest Rate Differential — The gap between two countries' benchmark rates, the main driver of FX forward pricing and carry; its expected direction moves spot more than its level
- Intrinsic Value — The cash immediate exercise would yield, max(S minus K, 0) for a call; the premium's hard floor that survives to expiry, with the remainder being time value
- ITM — An option whose immediate exercise pays, carrying intrinsic value; deep ITM tracks the underlying near delta 100 and decays slowly, a financed substitute for owning it
- Lease Rate — Interest rate for borrowing physical gold, computed as dollar rate minus GOFO; spikes flag physical scarcity and looming short squeezes
- London Fix — Twice daily LBMA electronic auction setting the benchmark gold price that settles ETFs, derivatives, and reserves; concentrated flow creates tradeable patterns
- Moneyness — Relationship between an option's strike and spot spanning ITM, ATM, OTM; sets the intrinsic versus time value split and approximates delta
- Old Crop New Crop — Price spread between current harvest and next harvest futures; a direct read on present tightness versus expected future balance sheets
- OTM — Options with zero intrinsic value and pure time value; cheap convex tail hedges and premium harvesting fodder driven entirely by implied vol
- Payoff Diagram — Plot of a position's profit against underlying price at expiry; the 4 building block shapes that compose every multi leg strategy
- Physical Premium — Price paid above the exchange benchmark for delivery at a specific location; reveals regional tightness that flat futures cannot show
- Premium — Upfront price a buyer pays for an option, equal to intrinsic plus time value; the buyer's maximum loss and seller's maximum gain
- Process Margin — Value of outputs minus cost of inputs earned by whoever runs the conversion asset; the single shape behind crack, crush, and spark spreads
- Purchasing Power Parity — Theory that an identical basket should cost the same across currencies; a slow multi year FX valuation anchor, useless for short term timing
- Put Option — Right to sell the underlying at a fixed strike; capped cost downside insurance for producers, or premium income with large tail risk when sold
- Quality Spread — Price gap between 2 crude grades differing in API gravity or sulfur; trades refinery economics and regulation with lower vol than flat price
- Real Effective Exchange Rate — Trade weighted, inflation adjusted currency valuation index; mean reverts over 5 to 15 years, making it a value signal but a poor timing tool
- Relative Value Trade — Position that profits from a change in the price relationship between related instruments rather than outright direction; the core of professional commodity trading
- Reservation Price — A market maker's inventory adjusted fair value from Avellaneda Stoikov; skews quotes away from mid to attract offsetting flow and shed position
- Risk Reversal — Implied vol difference between a 25 delta call and put; the primary directional skew measure and a near zero cost skew bet
- Roll Yield — P&L from rolling a futures position along the curve; backwardation pays carry, contango charges it, often dominating multi month returns
- Scrap Ratio — Recycled metal price relative to primary metal; rising primary prices trigger scrap substitution that forms a soft supply ceiling for base metals
- Seasonality — Recurring annual price and spread patterns driven by weather, harvest, and demand cycles; the baseline separating a real signal from noise
- Storage Economics — Costs and capacity of holding physical inventory; caps contango at full carry and drives convenience yield spikes when tanks run empty
- Strike Price — The fixed transaction price locked at contract creation that anchors an option on the moneyness scale and sets the threshold for exercise, breakeven, and premium outlay
- Sweet vs Sour — Crude classification by sulfur content where the sweet premium over sour is an actively traded quality spread driven by refinery desulfurization capacity and environmental rules like IMO 2020
- TC RC — Smelter treatment and refining charges that signal concentrate versus smelting capacity balance; collapsing TC/RCs forecast refined copper tightening 3 to 6 months ahead
- Time Spread — Near minus deferred futures price difference that isolates curve shape from flat price; the most liquid oil spread, positive signals backwardation and near term tightness
- Time Value — The premium above intrinsic value that prices the chance of further favorable movement; largest at the money, driven by implied volatility, and decayed to zero at expiry by theta
- Troy Ounce — The 31.1035 gram precious metals unit, 9.7% heavier than the avoirdupois ounce; confusing the two misprices cross exchange gold and silver quotes by nearly 10%
- Uncovered Interest Parity — The theory that spot moves offset interest differentials, empirically rejected via the forward premium puzzle; its persistent failure is why carry trades earn 4 to 6% annually
- Vanilla Option — The simplest single strike single expiry call or put; FX quotes it by delta and tenor, and its implied vol defines the surface pricing every exotic
- Weather Premium — The risk buffer built into grain futures during planting and pollination that unwinds 10 to 20% when weather turns favorable; sized inversely to stocks to use

## Microstructure (26)

- Adverse Selection — The market maker's risk that a quote is a free option to better informed counterparties; the single largest cost in FX making, managed through tiering, last look, and markout
- Aggregated Data — Tick events compressed into OHLCV bars for medium frequency research, trading path detail for tractability; bar size and boundary alignment materially shift backtest results
- Bid-Ask Spread — The gap between best bid and ask that prices immediacy; every round trip costs at least one spread, dominating cost for high turnover spread traders
- Client Tiering — Charging each client a spread scaled to their historical markout toxicity; the primary OTC defense that lets dealers keep profitable uninformed flow while pricing informed flow out
- Depth of Book — Resting order volume at every price level beyond top of book; the primary input for estimating large order market impact and a warning signal when depth evaporates before news
- Flow Signals — Predictive signals from the direction and urgency of customer order flow; banks seeing 10 to 15% of global FX detect macro shifts days before price, outsiders reconstruct weaker versions from ECN tapes
- Half Spread — Half the bid ask spread, the cost of a single trade from mid; the fundamental unit of FX transaction cost analysis and a maker's gross revenue per side before adverse selection
- Inventory — The net position a market maker accumulates as a byproduct of quoting, not by choice; flattening it quickly while earning the spread is the central making challenge
- Liquidity — The ease of trading size without moving price, measured by spread, depth, volume, and Kyle's lambda; concentrated in front months and evaporates precisely when you need to exit
- Market Impact — The price movement your own trade causes, split into reversing temporary and lasting permanent components; scales as the square root of size over ADV and caps tradeable position size
- Markout — Post trade price movement measured over a fixed horizon; the primary tool for scoring execution quality, flow toxicity, and market making profitability
- Mid Price — Arithmetic average of best bid and ask; the TCA benchmark for execution quality, but misleading when the book is thin or skewed
- Positioning Signal — Contrarian read of aggregate net long or short data from COT and surveys; extreme positioning flags crowded trades vulnerable to violent unwinds
- Quote — A price shown to the market signaling willingness to buy or sell at that level; the fundamental act of market making
- Quoting — Continuously streaming bid and ask prices as the core market maker activity; an engine skews quotes for inventory, volatility, and adverse selection
- Round Trip — A buy plus a sell of the same instrument; you pay half a spread per leg, setting the minimum cost any strategy must beat
- Skew Microstructure — Asymmetry between bid side and ask side order book volume; one of the most reliable directional predictors at horizons under 10 seconds
- Slippage — The gap between intended and actual fill price from spread crossing, impact, and delay; the difference between a backtest and reality
- Sniping — Hitting a maker's stale quote before it refreshes for near risk free profit; the edge is latency, not fundamental value
- Stale Quote — A price not refreshed after the market moved; a guaranteed loser for the quoter and the primary source of sniping losses
- Sweep — A large aggressive order consuming multiple book levels at worsening prices; the primary market impact mechanism and a signal of informed urgency
- Tick Data — Every trade and quote update recorded with microsecond timestamps; the raw material for microstructure research, demanding heavy storage and noise handling
- Top of Book — The best bid and ask forming the BBO, the tightest immediate execution price; silent on available size beyond the first units
- Toxic Flow — Client flow that consistently predicts price moving against the maker who filled it; the empirical face of adverse selection measured through markouts
- Turnover — How frequently positions are flattened and reestablished; it multiplies round trip cost and sets the per trade alpha hurdle a strategy must clear
- Two Way Price — A simultaneous bid and ask shown together, forcing the counterparty to declare direction; the standard convention of market making

## Risk (24)

- Basis Risk — Residual risk left when a hedge instrument differs from the exposure by location, grade, or timing; it converts flat price risk into spread risk
- Carry Unwind — Rapid simultaneous reversal of carry trades on a volatility spike; funding currencies like JPY surge, correlations converge, and months of income vanish in days
- Convexity — A nonlinear payoff that gains disproportionately from large moves while losing little on small ones; the shape of risk that decides tail survival
- Correlation Breakdown — Sudden shift in cross asset correlations during stress that pushes diversified positions to lose together; the tail risk that undermines risk parity
- Daily Loss Limit — Caps how much a desk can lose in one session before trading stops; typically sized at 3 to 5 times daily PnL volatility
- Expected Shortfall — Average loss on the days worse than VaR; captures the tail depth VaR ignores and runs 2 to 3 times VaR for fat tailed commodities
- Gap Risk — Price jumps discontinuously past where a stop would fill, so realized loss is a multiple of intended risk; only options or being flat protect
- Hard Limit — Absolute system enforced threshold that fires the kill switch and may auto flatten on breach; the last line before a firm ending loss
- Hedging — Offsetting position that trades large price risk for smaller basis risk plus cost; distinct from relative value by intent, not instrument
- Implied Volatility — Market's forward looking price variability backed out of option prices; running 1 to 4 points above realized vol is a persistent premium for sellers
- Inventory Risk — Risk that price moves against the inventory a market maker builds while quoting; managed by skewing quotes and fast flattening, not stops
- Kill Switch — Emergency mechanism that mass cancels every resting order and blocks new ones in under 100 ms; the panic button that prevents a Knight Capital event
- Leverage — Controlling large notional with a sliver of posted capital; a WTI contract runs near 13 times capital, amplifying both PnL and forced liquidation risk
- Liquidity Risk — Cannot exit a position at a reasonable price when needed; market and funding illiquidity feed each other and turn hedged spreads into naked bets
- Margin — Collateral posted to guarantee futures performance; falling below maintenance triggers a call, and forced deleveraging amplifies moves beyond fundamentals
- Maximum Drawdown — Largest peak to trough equity decline before a new high; asymmetric recovery makes it the binding survival constraint, since 50 percent lost needs 100 percent regained
- Overnight Risk — Holding through closed or thin hours where you cannot react; combines gap, event, and session liquidity risk, sized at 25 to 50 percent of intraday limits
- Position Limit — Maximum contracts held long or short across exchange, regulatory, and internal tiers; prevents cornering and caps single bet loss, smallest limit binds
- Soft Limit — Warning threshold at 60 to 80 percent of the hard limit; the yellow light that buys time to cut exposure before a forced kill switch fire sale
- Structural Break — Permanent, testable shift in a relationship's parameters; the enemy of mean reversion, since the old mean is gone and reverting to it loses money
- Tail Risk — Rare extreme moves far outside what a normal distribution predicts; fat tails make 8 to 10 sigma commodity events routine, favoring convex protection over diversification
- Value at Risk — Single number for the loss threshold not breached on X percent of days; a fence around normal losses that says nothing about how far you fall beyond it
- Volatility — Standard deviation of returns and the denominator of trading; sets position size, spread valuation, and option prices; clusters and mean reverts
- Volatility Smile — Pattern of implied vol across strikes at one expiry; its shape reveals which direction the market fears, with commodities often showing positive call skew

## Macro (23)

- Central Bank Buying — Sovereign gold accumulation above 1,000 tonnes per year since 2022; a price insensitive demand floor that broke the real rates gold link
- Central Bank Intervention — A central bank buying or selling its own currency to steer the rate; produces gap moves that stops and risk models cannot survive
- Central Bank Policy — Rate and balance sheet tools that set the cost of money; hits commodities through the USD, demand, and financing channels
- Chokepoint — Narrow maritime straits carrying most seaborne oil; the largest source of geopolitical risk premium, worst when spare capacity is thin
- Commodity Currencies — Exchange rates of resource exporters that track their dominant export; a liquid FX proxy for expressing commodity views
- DXY Correlation — Persistent inverse link between the trade weighted dollar and USD priced commodities; a regime filter that supply shocks can override
- Geopolitical Risk — The risk premium markets pay for potential supply disruptions; small and persistent but asymmetric, best traded through out of the money options
- Green Metals — Copper, nickel, lithium, cobalt, and rare earths critical to electrification; policy driven structural demand running against slow mine supply
- Intervention — Central bank entering FX to move its own currency; the primary tail risk in carry trades, gapping violently through stops
- Macro Regime — Growth and inflation combined into 4 quadrants; the highest level strategic call that determines which asset classes and factors work
- Monetary Policy Divergence — Central banks moving rates in opposite directions; the strongest persistent FX trend driver, reversing violently when the rate gap narrows
- Petrocurrency — Currency of an oil exporter linked to crude through the trade balance; NOK, CAD, RUB, BRL, MXN as tradeable oil proxies
- Real Interest Rates — Nominal rates minus inflation, quoted directly by TIPS yields; the dominant driver of gold and the opportunity cost for all assets
- Real Rates Regime — The prevailing level and direction of inflation adjusted rates; a single dial carrying -0.7 to -0.9 correlation with gold
- Regime Shift — A fundamental change in the data generating process; correlations and vol reset, breaking strategies calibrated on the prior regime
- Risk-On Risk-Off — Markets oscillating between chasing risk and fleeing to safety; cross asset correlations spike as everything moves as one risk factor
- Safe Haven Assets — Instruments that hold value in crises through negative tail correlation; gold, Treasuries, JPY, CHF, USD, with initial liquidation risk
- Spare Capacity — Idle oil production that can restart within 90 days; the buffer that caps prices and sizes the geopolitical risk premium
- Supply Shock — Sudden change in commodity availability forcing rapid repricing; the temporary versus permanent duration call decides whether to fade or trend
- Terms of Trade — The ratio of a country's export prices to import prices; the strongest fundamental predictor of commodity linked currencies, with backtest Sharpe near 0.5
- Terms of Trade Shock — A sudden large swing in a country's export to import price ratio from commodity moves; the currency adjusts over 3 to 12 months, creating persistent tradeable FX trends
- TIPS Breakeven — Nominal yield minus TIPS yield, the market's expected inflation; separates real rate moves from nominal, the distinction that drives gold
- Yield Curve Slope — The 10Y minus 2Y spread (2s10s), the market's cleanest cycle gauge; inversion leads recessions and four steepening or flattening regimes read the growth and policy path

## Quantitative (28)

- Charm — The rate delta drifts as time passes with spot unchanged; leaves a Friday hedged book non neutral by Monday and dominates 0DTE delta management
- Color — The rate gamma changes as time passes; balloons the hedging cost of any short option in its final week and drives explosive 0DTE gamma growth
- Correlation — The linear co movement between 2 assets from -1 to +1; foundation of portfolio risk and spread sizing, unstable and spiking toward 1 in crises
- Delta — Option price change per $1 spot move and approximate ITM probability; the hedge ratio and the axis organizing the FX vol surface
- Gamma — The rate of change of delta, the payoff curvature; how delta hedged options monetize realized versus implied vol and the core risk of short option books
- Greeks — The full family of option risk sensitivities from delta to third order; a dashboard mapping how price responds to spot, vol, time, and rates
- Kurtosis — Tail fatness of a return distribution versus normal; why parametric VaR and Black Scholes understate the frequency of extreme commodity and EM FX moves
- Mean Reversion — The tendency of a price or spread to return to its long run average; foundation of spread trading, valid only for stationary cointegrated series
- Momentum Cross Asset — Systematic time series momentum buying recent winners and shorting losers across assets; the core CTA factor, strong in trends and painful at regime turns
- Observation Date vs Forward Date — The two date axes of a forward price panel; keying the wrong one turns curve shape into fake returns and silently corrupts every risk number
- Realized Volatility — The actual annualized standard deviation of past returns; the backward looking benchmark against implied vol that defines the vol risk premium
- Rho — Option price sensitivity to the risk free rate; a rounding error for short dated options but material for multi year FX and gold options through the forward
- Risk Parity — Portfolio construction sizing each asset to contribute equal risk; levers low vol bonds and cuts gross exposure across the book when vol spikes
- Sharpe Ratio — Excess return per unit of return standard deviation; the primary performance metric, scalable by position size, and almost always lower live than in backtest
- Skewness — The asymmetry of a return distribution; commodities skew positive on supply spikes while FX carry skews negative with violent unwinds
- Speed — The rate gamma changes as spot moves; explodes near barriers and drives the asymmetric hedging flow behind expiry pinning
- Stocks to Use Ratio — Ending inventory divided by annual consumption; the primary tightness gauge for grains, with a convex price relationship that spikes below critical thresholds
- Theta — The daily decay of an option's time value; the rent a holder pays or a seller collects, accelerating into expiry as the direct tradeoff to gamma
- Ultima — Third order vol greek, the rate volga changes with vol; negligible in calm markets but dominates deep OTM repricing when vol explodes
- Value Cross Asset — Contrarian systematic factor buying below fair value and selling above across FX, commodities, and bonds; slowest factor, naturally hedges momentum crash risk
- Vanna — Cross greek measuring delta sensitivity to vol; drives FX dealer rehedging flows from exotic books that predictably push spot 20 to 50 pips
- Vega — Option price sensitivity to a 1 point implied vol move; the dominant risk on any options book and vol's primary tradeable exposure
- Veta — Rate at which vega bleeds as time passes; thins long vol tail hedges and drives calendar spread P&L even with vol unchanged
- Vol of Vol — Volatility of volatility itself; the tail P&L driver that justifies smile curvature and destroys short vol books when vol regimes flip
- Vol Surface — 2D map of implied vol across strike and tenor, built in FX from ATM, risk reversal, and butterfly; the pricing engine for every exotic
- Volga — Second order greek measuring vega sensitivity to vol; gives OTM wings convexity and sets butterfly pricing, the vanilla way to trade vol of vol
- Z-Score — Number of standard deviations a reading sits from its mean; the primary mean reversion entry signal that normalizes spreads across units
- Zomma — Cross greek dGamma/dVol; shifts gamma from ATM toward the wings as vol rises, compounding subsequent spot losses on short OTM positions

## Freight and shipping (32)

- Ballast Leg Economics — Pricing the empty repositioning voyage into the freight quote so round trip TCE, not the laden rate, reflects true vessel earnings; often halves the daily figure
- Baltic Exchange and the Dry Indices — London panel assessed dry bulk freight benchmarks whose BDI blends Capesize, Panamax, and Supramax sub indices and sets the settlement reference for Forward Freight Agreements
- Baltic Route Codes — Standardised labels like C3 and P2A that fix cargo, vessel size, and port pair for one voyage, defining exactly what an FFA settles against and where basis risk hides
- Bunker Risk — Marine fuel price moving against you between fixing a voyage and bunkering; at 40 to 60 percent of voyage cost, it dominates P&L
- Bunkers, IFO versus MGO, and the Bunker Hedge — Marine fuel grades split by sulphur and refining, 40 to 60 percent of voyage cash cost; hedged with gasoil futures or port index swaps that carry basis risk
- Charter Party — The written contract that hires a ship, where clause wording on laytime, demurrage, and off hire can move more money than the headline freight rate
- Dry Bulk versus Wet Bulk — Splits freight into solid cargo on bulk carriers versus liquid cargo on tankers; mechanically separate fleets with their own indices, demand drivers, and no cross hedging
- EEXI and CII Regulations — IMO carbon rules forcing slow steaming: EEXI caps engine power once, CII grades annual efficiency; both remove effective tonnage and tighten freight supply
- FFA Settlement and Rolls — Dry bulk FFA months settle on the average of every index day, so the front month loses sensitivity to spot as days lock in, and rolls carry no storage arbitrage
- Forward Freight Agreement — Cash settled swap on a Baltic freight route, letting a trader fix a shipping rate on paper months ahead with no vessel involved
- Freight — Seaborne shipping cost quoted in Worldscale; the gating variable deciding whether cross basin crude arbitrage is economic, and one of the most volatile inputs in commodities
- Freight Basis Risk — Residual gap left after hedging a physical lane with an index FFA; the wedge between your route and the Baltic basket where hedged freight PnL lands
- Freight Options — Asian style options on FFA routes settling against the average Baltic assessment; pay a premium to cap or floor freight cost while keeping favourable moves
- Freight Rate Risk — Exposure of PnL to changes in the cost of moving cargo by sea; the gating variable that decides whether a location arbitrage clears
- Hedge Ratio — Hedge units per unit of physical exposure; a proxy hedge sizes the closest liquid contract by relative moves and keeps the basis risk
- Laytime, Demurrage and Despatch — The voyage charter time framework where exceeding the loading and discharge allowance triggers daily demurrage penalties while beating it earns half rate despatch; the largest source of cash leakage on a fixture
- Market Hire — Prevailing daily time charter rate you mark open period freight positions against; the freight forward curve compressed into one number
- Notice of Readiness — The master's notice that starts laytime only if valid on where, ready and when; berth, port and WIBON terms decide who pays for waiting
- Physical vs Paper Freight — The two ways to take a freight view: chartering real steel with operational alpha and capital tied up, versus cash settled FFAs on a Baltic index; the core desk capital allocation question, with basis as residual
- Port Congestion and Waiting Time — Vessels queuing at anchor shrink effective fleet supply without changing fleet size; anchorage counts lead the Baltic dry indices
- Relet — Charter a ship in at fixed hire, employ it out on voyages, and pocket the TCE minus hire margin; structurally long freight
- Scrubber Spread — VLSFO minus HSFO marine fuel spread (Hi5), the per tonne saving that decides whether a scrubber retrofit pays or strands capex
- Shadow Fleet — Aging, opaque, uninsured tankers moving sanctioned oil; enforcement intensity sets the discount on capped grades and mainstream freight demand
- TC In and TC Out — Operator rents a ship in at fixed cost then relets or trades it out; the sublet spread is a directional freight position
- Time Charter — Hiring a whole ship at a fixed daily rate while paying voyage costs; the period rate embeds the freight forward curve
- Time Charter Equivalent — Converts a per tonne voyage into USD per day earnings gross of OPEX so a freight desk can rank a spot voyage against period time charter hire
- Vessel Classes and Deadweight Tonnage — Standard dry bulk size bands from Handysize to VLOC plus payload capacity; matching hull to route and berth decides voyage economics
- Voyage Charter — The spot freight contract paying an owner a fixed rate per tonne while the owner burns bunkers and absorbs delay, locking the trader's transport cost
- Voyage Charter vs Time Charter — The 2 ways to hire a ship, splitting who pays bunkers and bears freight risk; the first risk decision that tells a freight trader what to hedge
- War Risk Premium — The per voyage marine insurance charge for transiting a contested chokepoint that becomes a hard per barrel toll, keeping the Brent curve bid even as flat price fades
- Wet Tanker Classes — The tanker size ladder from MR to VLCC crossed with the dirty versus clean split, fixing which cargoes a ship lifts and which freight market prices it
- Worldscale — Tanker freight quoted as a percentage of a yearly flat rate per route; WS140 on a 15 $/t flat rate is 21 $/t, a ruler rather than a price

## Instruments (41)

- Aluminum Futures — Most traded LME base metal (AH), a proxy for energy and industrial policy since electricity is 30 to 40% of smelting cost and China makes 60% of supply
- AUD/USD — The aussie, the most liquid FX proxy for China linked metals demand; tracks iron ore and copper and the RBA versus Fed rate gap
- Brent Crude — Global seaborne crude benchmark pricing roughly 2/3 of traded oil; a BFOET basket driven by OPEC+ output and Middle East geopolitics, gauged by M1 to M6 backwardation
- Cocoa Futures — Raw chocolate bean contract; the most volatile soft, with 70% of supply from Ivory Coast and Ghana, so West African weather and disease drive violent supply shocks
- Coffee Futures — Arabica green coffee (KC); a single Brazilian frost between June and August can move price 20% in a session, and the Arabica Robusta spread is the core softs relative value trade
- Copper Futures — The most traded base metal, called Dr. Copper because its price leads global growth; China consumes roughly 50% of refined supply
- Corn Futures — CBOT benchmark (ZC) for feed and ethanol corn; price is set by US Midwest pollination weather, the soybean acreage fight, and WASDE balances
- Cotton Futures — ICE No. 2 cotton lint; demand tracks global textiles and GDP rather than food, with polyester substitution above $1/lb capping rallies and Chinese reserve policy dominating
- Dubai Crude — Medium sour Middle East to Asia benchmark priced through Platts swaps; the reference for Aramco Asian selling prices, traded against Brent via the EFS spread
- DXY — Geometric weighted USD index against 6 majors, 57.6% euro; the shorthand for broad dollar strength that pressures every USD priced commodity
- EUR/USD — The most traded pair, near 23% of FX turnover; primary expression of Fed versus ECB divergence and the anchor for the USD complex
- Gold Futures — The only major commodity trading as a monetary asset, pricing real interest rates, USD strength, and safe haven demand simultaneously
- Henry Hub Natural Gas — US natural gas benchmark (NG) at the Louisiana pipeline hub; the world's cheapest major gas, whose spread to TTF and JKM sets global LNG export flows
- KC Wheat Futures — High protein hard red winter bread wheat (KE); the clean Southern Plains drought and protein scarcity trade, best expressed as the spread over Chicago
- Lead Futures — The least volatile base metal, 85% consumed by lead acid batteries; a 95% recycling rate makes secondary supply dominant and caps upside
- Nickel Futures — Volatile metal split between Class 1 battery grade (LME deliverable) and Class 2 stainless steel feed; the 2022 LME squeeze spiked it to $100,000/tonne
- NZD/USD — The kiwi, cleanest FX proxy for dairy terms of trade through GlobalDairyTrade auctions; a high beta carry currency that shadows AUD/USD
- Palladium Futures — Catalytic converter metal for gasoline vehicles (85% of demand), Russia and South Africa dominated; EV adoption is flipping it from deficit to surplus
- Platinum Futures — Precious metal for diesel catalysts, jewelry, and hydrogen fuel cells; South Africa supplies 70%, and it trades at an anomalous discount to gold since 2015
- RBOB Gasoline Futures — Unfinished gasoline blendstock (RB) delivered in New York Harbor; the light end of the barrel and most seasonal refined product, driven by summer driving demand and the gasoline crack
- S&P 500 — Float weighted index of 500 large US firms; the cleanest real time read on global risk appetite, inverse to the VIX, driving commodity and FX correlations
- Silver Futures — Dual investment and industrial metal, 50% industrial demand; amplifies gold moves 1.5 to 2x, anchoring the gold silver ratio trade
- Soybean Futures — Raw oilseed at the front of the crush spread; flat price is a proxy for US China trade and the Brazilian harvest, crushed into meal and oil
- Soybean Meal Futures — High protein feed residue from crushing beans (ZM); usually the larger crush product by value, so meal strength pulls the whole soybean complex higher
- Soybean Oil Futures — Vegetable oil crush product (ZL) whose price is set by biofuel mandates and renewable diesel margins more than food; traded against heating oil via BOHO
- Sugar Futures — ICE No. 11 raw cane sugar; the Brazilian sugar ethanol parity ties it to crude oil, and cane switching is the single most mobile variable in the global supply balance
- Tin Futures — The smallest and most illiquid LME base metal, half consumed as electronics solder; thin market plus concentrated supply drives sharp 10 to 20% moves
- TTF Natural Gas — Main European natural gas benchmark, a virtual Dutch hub priced in euros; driven by Norwegian flows, LNG arrivals, and storage, and arbed against Henry Hub and JKM
- ULSD Heating Oil Futures — NYMEX diesel and heating oil contract (HO), the middle of the barrel; the distillate crack reads industrial and freight momentum, with winter heating and export bans as swing factors
- Urals Crude — Russia's primary medium sour export grade; the Urals Brent discount is the cleanest gauge of sanction enforcement and the 2 tier global oil market
- US 10Y Treasury — 10 year US government note whose yield anchors global discount rates, the dollar, and gold; high duration, traded through CBOT ZN futures
- US 2Y Treasury — Front end US note, the most Fed policy sensitive point on the curve; cleanest read on the expected rate path, low duration, traded via ZT
- USD/BRL — High yielding LatAm pair on Brazil's ag and metals exports and top Selic carry; domestic fiscal shocks, not commodities, usually break the carry
- USD/CAD — The loonie, quoted inverse; a petrocurrency tracking WTI and the WCS discount plus the BoC versus Fed gap, watch the differential not flat crude
- USD/CHF — The swissie, haven versus haven; the franc is a gold correlated carry funding currency shaped by an unusually active, intervention prone SNB
- USD/CLP — The cleanest FX copper proxy, Chile mining a quarter of world copper; tracks the metal and Chinese demand, decouples on mining policy risk
- USD/NOK — The nokkie, Europe's cleanest liquid oil currency on Brent; thin and high beta, gaps hard in risk off with recurring GPFG sovereign fund flows
- USD/ZAR — Rand per dollar, a high beta emerging market carry pair that trades as a gold and platinum export proxy and sells off first in any risk off move
- Wheat Futures — Chicago soft red winter benchmark (ZW); the most geographically dispersed grain, where Black Sea supply and export politics move price more than US weather
- WTI Crude Oil — Primary US crude benchmark with physical delivery at landlocked Cushing; storage constraints there drove the negative price of April 2020 and dominate front curve dynamics
- Zinc Futures — Galvanizing metal (50% of demand) tied to steel and construction cycles; the lead/zinc ratio is a core relative value pair

## Markets (6)

- CLS — FX settlement system that eliminates Herstatt risk by settling both currency legs simultaneously; clears over $6 trillion daily across 18 currencies
- COMEX — CME's primary metals futures exchange where US hours price discovery happens; its COT positioning data is the key gold and silver sentiment gauge
- LBMA — London OTC market for wholesale physical gold and silver; sets the twice daily benchmark price and the Good Delivery bar standard the world references
- LME — Premier base metals exchange with a unique daily prompt date system; its cash to 3 month spread is the key physical tightness indicator
- SHFE — China's yuan denominated metals futures exchange; the SHFE to LME price gap, adjusted for VAT and freight, drives physical import flows
- Strait of Hormuz — The most important energy chokepoint, carrying roughly 20% of global oil; disruption threats add $5 to $15/barrel of crude risk premium

## Strategies (22)

- Arabica-Robusta Spread — Trades the quality gap between Arabica (KC) and Robusta (RC) coffee; roaster substitution anchors mean reversion, but Brazil frost can blow it open
- Brent-WTI Spread — Prices the gap between seaborne Brent and landlocked WTI at Cushing; anchored by transportation economics, it mean reverts unless infrastructure regimes shift
- Calendar Spread — Buys one delivery month and sells another of the same commodity, isolating forward curve shape while cancelling most directional price risk
- Cash and Carry Arbitrage — Buy spot, store it, and sell a future to lock a fixed carry profit; this arb caps contango, with storage the binding constraint
- Cocoa NY-London Spread — Trades ICE US cocoa minus London cocoa converted to dollars, capturing bean quality differentials, GBP/USD moves, and regional grind demand
- Crack Spread — Refiner's gross margin, refined product value minus crude cost; both a margin hedge and a real time read on crude demand
- Crush Spread — Soybean processing margin, meal plus oil value minus bean cost; the agricultural twin of the crack spread, quoted in cents per bushel
- Gasoline Crack — RBOB minus crude refining margin, the most seasonal energy spread; widens into US summer driving season from spring lows
- Gold-Copper Ratio — Gold divided by copper as a single fear versus growth gauge; rising ratio signals fear, falling signals industrial optimism
- Heating Crack — Middle distillate minus crude refining margin, ULSD or gasoil; widens on Northern Hemisphere winter heating and tracks industrial diesel demand
- Henry Hub-TTF Spread — US versus European gas price gap, anchored by the full chain LNG netback cost that decides whether cargoes sail to Europe
- Inter-Commodity Spread — Long one commodity, short a related one; profits from relative pricing anchored by processing, substitution, or shared demand linkage
- KC-Chicago Wheat Spread — Hard red winter minus soft red winter wheat, the market price of milling protein and Southern Plains drought; reverts only at harvest
- Location Arbitrage — Same commodity priced at different locations; the spread is bounded by transport cost and closes when physical flows respond
- Platinum-Palladium Spread — Two metals doing the same catalytic converter job; substitution at price extremes gives the spread a structural ceiling and floor
- SHFE vs LME Arb — Chinese versus international base metal prices after VAT, freight, and FX; the import parity window driving physical metal flows into China
- Soybean-Corn Spread — Soybean divided by corn, the acreage battle ratio that mean reverts through spring planting decisions hitting supply 6 months later
- Spread Trade — Simultaneous long and short in 2 related contracts, profiting from the price difference not direction; lower volatility, margin, and risk
- Straddle — Long ATM call plus put at one strike, the purest volatility bet; the benchmark FX option quote at each tenor
- Strangle — Long OTM call plus put at 25 delta strikes, cheaper than a straddle but needs a bigger move; the butterfly building block
- Sugar-Ethanol Spread — Brazilian mill mix, sugar parity versus ethanol parity per tonne of cane, carrying a hidden oil beta through the pump
- Variance Swap — Pure realized variance bet with no direction, delta, or theta; squaring returns means one shock dominates and destroys the short

## People and firms (4)

- CTA — Systematic managed futures manager, mostly trend following across all liquid futures; largest systematic commodity participant, prized for crisis alpha
- OPEC — Cartel of 13 producers setting quotas over roughly 30% of global crude, with Saudi Arabia as swing producer; Vienna meetings move Brent $3 to $10 in a session
- OPEC+ — Broader oil coalition of the 13 OPEC members plus 10 partners including Russia, controlling roughly 50% of global output; its internal fractures cause the largest supply shocks
- Trafigura — One of the largest independent physical trading houses, asset backed and employee owned; its edge is logistics, financing, and arbitrage, hedging every barrel on paper to isolate basis

## Data and indicators (16)

- API Report — Unofficial Tuesday 4:30 PM ET petroleum inventory print from the industry trade group that previews the EIA by 18 hours and moves overnight WTI
- China PMI — Monthly manufacturing survey (NBS and Caixin) of the largest base metals consumer where the surprise versus consensus, not the level, moves copper, AUD, and iron ore
- COT Positioning — Percentile analysis of managed money net length from the CFTC report; extremes above the 90th or below the 10th mark crowded trades vulnerable to a catalyst driven unwind
- COT Report — Weekly CFTC breakdown of US futures open interest by trader category, released Friday for Tuesday positions; the standard source for spotting crowded speculative extremes
- Dollar Index — Weighted geometric mean of USD against 6 currencies, 58% EUR, unchanged since 1973; the daily read on broad dollar strength with inverse correlation to commodities
- EIA Report — Official Wednesday 10:30 AM ET US petroleum status report, the highest frequency energy release; the deviation from consensus, with Cushing stocks separate, moves WTI within seconds
- ETF Flows — Daily change in physical metal held by precious metal ETFs like GLD; the visible investment demand gauge that separates real money rallies from fragile speculative ones
- FX Fix — The WM/Reuters 4PM London benchmark, a 5 minute median that anchors index rebalancing flows; the most important recurring microstructure event in global FX
- ICCO — Intergovernmental cocoa body publishing quarterly grindings and annual surplus or deficit forecasts; its deficit revisions steepen the curve into backwardation, cocoa's answer to WASDE
- ICE Cocoa Stocks — Certified cocoa in ICE warehouses deliverable against futures, the tightest measure of immediately available supply; falling stocks near expiry drive front month backwardation
- IEA — Paris consumer side agency whose monthly Oil Market Report drives medium term positioning; demand and supply revisions move 6 to 24 month calendar spreads, not the front
- LME Warehouse Stocks — Daily visible base metals inventory in LME approved warehouses; rate of change and the cancelled warrant ratio flag physical demand and looming squeezes before metal moves
- VIX — CBOE index of expected 30 day SPX volatility from a model free option strip; the fear gauge and risk on risk off thermometer that triggers cross asset carry unwinds above 25
- VVIX — Implied volatility of VIX options, the vol of vol; a high VVIX with calm VIX signals quiet tail hedging that often precedes a volatility spike and carry unwind
- WASDE — USDA monthly global crop balance sheet released near the 10th; the ending stocks and stocks to use figures routinely swing corn, wheat, and soybeans 3 to 5% within minutes
- West African Port Arrivals — Weekly cocoa bean arrivals at Ivory Coast and Ghana ports, the highest frequency supply indicator; cumulative shortfalls versus prior seasons front run ICCO production estimates

## Infrastructure (24)

- API — Structured message interface connecting trading systems to exchanges, brokers, and data providers, where FIX and WebSocket carry order flow while slow REST handles reference data
- Branch Prediction — CPU guesses which side of a conditional runs; each misprediction costs 5 to 7 ns, and data dependent pricing branches defeat it unless rewritten branchless
- Cache Locality — Laying out data contiguously so the CPU reads from 1 ns cache rather than 100 ns RAM; arrays over linked structures keeps the hot path fast
- Cache Miss — CPU stall when requested data is absent from cache; an L3 miss to RAM costs roughly 100 ns and can double tick to trade
- Co-location — Placing servers inside the exchange data center to cut round trip latency to microseconds versus tens of milliseconds remote; table stakes for electronic market making
- Cold Path — The periodic non latency critical part of a system handling risk, P&L, and reporting in Python, feeding recalibrated parameters to the hot path
- Data Feed — Live exchange stream of prices, sizes, and trades; Level 1 shows top of book while Level 2 shows full depth, and stale feeds trade on phantom prices
- Execution Algorithms — Slice large parent orders into timed child orders to minimize market impact and slippage across benchmark, aggressive, and passive families
- FIX Protocol — Standardized tag=value messaging format for orders, cancels, fills, and market data; the lingua franca connecting firms to every major exchange and ECN
- Garbage Collection — Automatic memory reclamation in Java and Python that triggers stop the world pauses of milliseconds; why the hot path uses C++ or Rust instead
- Heartbeat — Periodic keep alive message confirming a connection is live; its real job is detecting silent disconnects while resting orders remain exposed on the exchange
- Hot Path — The code executing on every tick where nanoseconds decide queue position; ruthlessly optimized with no allocation, logging, or system calls
- Implementation Shortfall — Perold's gap between the decision price and realized execution, capturing market impact, timing drift, spread, fees, and opportunity cost from unfilled quantity
- Jitter — Variance in latency measured as P99 minus P50; the freeze spikes are exactly when fast competitors snipe your stale quotes
- Latency — Round trip delay between sending a message and receiving acknowledgement; physics floors wire latency at 5 microseconds per kilometer, so only colocation truly fixes it
- Latency Units — The millisecond, microsecond, and nanosecond scales for measuring system speed; knowing which applies to each stage prevents mismatched architecture and budgets
- Memory Allocation — Reserving RAM at runtime; malloc costs 100 to 500 ns with unpredictable tail spikes, so hot paths pre allocate object pools at startup
- POV — Execution algo that trades a fixed fraction of real time market volume, speeding up when active and slowing when quiet without needing a volume forecast
- Smart Order Routing — Automatically splits each order across fragmented venues by price, depth, fees, latency, and fill probability; decides where while execution algos decide when
- TCA — Post trade measurement of execution quality against VWAP, arrival, or close benchmarks; decomposes cost into spread, impact, timing, and opportunity to grade algos, brokers, and venues
- Throughput — Messages per second a system can process, distinct from per message latency; insufficient capacity queues messages during volatility spikes and produces stale quotes
- Tick to Trade — Total time from a market data update hitting the NIC to the resulting order leaving it; the single metric that sets passive queue position
- TWAP — Execution algorithm that slices an order into equal pieces at fixed time intervals ignoring volume; preferred for lumpy commodity liquidity and 24 hour FX where it resists gaming
- VWAP — Volume weighted average price serving as both the standard institutional execution benchmark and an algorithm that paces child orders proportional to expected volume per bucket

## Cases (4)

- 2020 Floating Storage — Steep 2020 contango paid houses to store crude on tankers and sell forward, until the rush pushed VLCC storage hire to about 86,000 $/day
- 2022 European Gas Crisis and US LNG — Russian pipeline cuts left LNG as the only fast supply, so flexible US offtake holders captured the TTF to Henry Hub gap while plants earned only fees
- Hunt Brothers Silver Corner 1980 — The Hunts took delivery until shorts could not find silver, until rule changes, scrap supply and margin calls broke the corner on Silver Thursday
- Probo Koala 2006 — Trafigura's gasoline blending margin on cheap coker naphtha rested on unpriced waste disposal, ending in the Abidjan dumping and settlements

## Index pages (13)

- Agricultural — Index and starter concept checklist for Agricultural
- Base metals — Index and starter concept checklist for Base metals
- Cases — Map of content for every case card in the vault
- Crude oil — Index and starter concept checklist for Crude oil
- Freight and shipping — Index and starter concept checklist for Freight and shipping
- Market and Desk Map — The whole complex in 1 page: the market tree by hub, every desk's book including cross hub trades, and the chains that link hubs
- Natural gas and LNG — Index and starter concept checklist for Natural gas and LNG
- Physical commodities — Learning area structured by commodity, complementing the concept based notes in the rest of the vault
- Power and renewables — Index and starter concept checklist for Power and renewables
- Precious metals — Index and starter concept checklist for Precious metals
- Reading log — Books, papers, reports, articles I read in the physical commodities learning path
- Refined products — Index and starter concept checklist for Refined products
- Strategies — Map of content hub linking every strategy playbook in the vault, grouped by type, separating executable trades from their underlying concepts

---

# Deepest notes

The 30 longest notes by word count, with their path. Load these in full when a question needs depth.

1. Market and Desk Map (2073 words) `Physical commodities/00 Market and Desk Map.md`
2. Sugar-Ethanol Spread (1993 words) `04-Strategies/relative-value/Sugar-Ethanol Spread.md`
3. Crack Spread (1816 words) `04-Strategies/relative-value/Crack Spread.md`
4. Trading Taxonomy (1758 words) `01-Concepts/market-structure/Trading Taxonomy.md`
5. Charter Party (1746 words) `01-Concepts/market-structure/Charter Party.md`
6. Bunkers, IFO versus MGO, and the Bunker Hedge (1687 words) `01-Concepts/pricing-and-valuation/Bunkers, IFO versus MGO, and the Bunker Hedge.md`
7. Time Charter (1647 words) `01-Concepts/market-structure/Time Charter.md`
8. Harvest Pressure (1631 words) `01-Concepts/pricing-and-valuation/Harvest Pressure.md`
9. Time Charter Equivalent (1518 words) `01-Concepts/pricing-and-valuation/Time Charter Equivalent.md`
10. EEXI and CII Regulations (1480 words) `03-Markets/EEXI and CII Regulations.md`
11. Voyage Charter (1476 words) `01-Concepts/market-structure/Voyage Charter.md`
12. Physical vs Paper Freight (1475 words) `01-Concepts/market-structure/Physical vs Paper Freight.md`
13. Freight Options (1473 words) `01-Concepts/market-structure/Freight Options.md`
14. Wet Tanker Classes (1469 words) `01-Concepts/market-structure/Wet Tanker Classes.md`
15. Laytime, Demurrage and Despatch (1461 words) `01-Concepts/market-structure/Laytime, Demurrage and Despatch.md`
16. KC-Chicago Wheat Spread (1458 words) `04-Strategies/relative-value/KC-Chicago Wheat Spread.md`
17. Baltic Exchange and the Dry Indices (1439 words) `06-Data-and-Indicators/Baltic Exchange and the Dry Indices.md`
18. Dry Bulk versus Wet Bulk (1437 words) `01-Concepts/market-structure/Dry Bulk versus Wet Bulk.md`
19. Full Carry (1420 words) `01-Concepts/pricing-and-valuation/Full Carry.md`
20. Forward Freight Agreement (1419 words) `01-Concepts/market-structure/Forward Freight Agreement.md`
21. Voyage Charter vs Time Charter (1419 words) `01-Concepts/market-structure/Voyage Charter vs Time Charter.md`
22. Relet (1415 words) `04-Strategies/relative-value/Relet.md`
23. Port Congestion and Waiting Time (1413 words) `01-Concepts/market-structure/Port Congestion and Waiting Time.md`
24. Scrubber Spread (1412 words) `04-Strategies/relative-value/Scrubber Spread.md`
25. Vessel Classes and Deadweight Tonnage (1406 words) `01-Concepts/market-structure/Vessel Classes and Deadweight Tonnage.md`
26. Baltic Route Codes (1383 words) `06-Data-and-Indicators/Baltic Route Codes.md`
27. War Risk Premium (1361 words) `01-Concepts/pricing-and-valuation/War Risk Premium.md`
28. Ballast Leg Economics (1349 words) `01-Concepts/pricing-and-valuation/Ballast Leg Economics.md`
29. Market Hire (1341 words) `01-Concepts/pricing-and-valuation/Market Hire.md`
30. Zomma (1326 words) `01-Concepts/quantitative/Zomma.md`
