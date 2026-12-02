# Run the Exchange

## Big Dawg Woof Woof Trading design activity

You are the founding engineering team of Big Dawg Woof Woof Trading, a startup building a retail stock-trading platform (sound familiar?) Customers open accounts, place orders, and watch their positions. You are a small startup, you have no legacy systems, and you get to build the event backbone from scratch. Huzzah!

## How the session works

- Work in teams of 3 to 5 around one shared canvas: a whiteboard or a large sheet of paper. Markers and sticky notes only.
- No laptops, no phones, no code. This is a design exercise, not a programming one.
- First you get 15 minutes to draw your base design.
- Then surprise cards get revealed one at a time. Each card changes something or breaks something. When a card lands, annotate your design to handle it.
- Do not erase anything. You annotate your design, you never rewrite it. By the end your canvas should show the whole process, layered.
- After the last card, a couple of teams present their canvas and we debrief together.

## The rules of the road

- Producers publish events to topics.
- Topics are partitioned logs keyed by ticker (you choose the key; be ready to defend it).
- Consumer groups independently track their own offsets.
- Nothing in a topic is ever edited or deleted.

Those are all the tools you need this morning. Everything on the cards can be handled with those four things

## What to draw

### 1. Topics

One row per topic. Add rows as you need them. Decide the event type each topic holds, the key it is partitioned by, and how many partitions it has.

| Topic name | Event it holds (one event type) | Key | Partitions |
| :--- | :--- | :--- | :--- |
| Orders | Buy/Sell | Ticker (AAPL/TSLA etc) | X |
| Market-Data |  | | |
| | | | |

> Topics are named for the **kind of fact**, not the verb: trades (executed trades, both buys and sells), orders (placed, filled, cancelled, order status), accounts (opened, closed, updated), maybe market-data for price ticks.

> When two topics would need to be read together in order by the same consumer, they probably belong in one topic, split by key instead. The partition and the key are where the ordering decision lives, not the topic list.

### 2. Consumer groups

One row per group. You already know four services will consume events: risk, compliance, notifications, and analytics. Say for each one what it reads and why it needs those events.

| Consumer group | Topic(s) it reads | Why it needs the events |
| :--- | :--- | :--- |
| risk | | |
| compliance | | |
| notifications | | |
| analytics | | |

### 3. Failure and recovery plan

Fill this in as each card is revealed.

| Question | Our answer |
| :--- | :--- |
| Traffic goes 10x at market open. What do we do? | |
| A service falls behind. What happens to its events? | |
| The same event arrives twice. What do we do? | |
| A consumer group must rebuild from past events. How? | |

## Assumptions

These are things you can take for granted. Do not spend time questioning them.

1. Every trade is an event: an immutable fact that happened once, at a moment in time.
2. The ticker symbol is available on every event.
3. Each service runs as its own consumer group. Services can crash and restart at any time.
4. A traffic spike will happen at market open. It always does. Plan for it.
5. You choose partition counts when a topic is created. Choose deliberately.
6. Delivery is at-least-once: a producer that does not hear back will retry.
7. You have no legacy systems and no maintenance windows. The platform is live from day one.


## SURPRISE!

### SURPRISE 1: Fraud Detection Joins

**The surprise:** The security team calls at 11:00. Effective immediately, every trade must also be evaluated by a new fraud detection service. Big Dawg Woof Woof's platform is live; there is no maintenance window.

**Kafka concept:** Consumer groups; each group independently tracks its own offsets; one topic feeds many services.

### SURPRISE 2: The Duplicate Order

**The surprise:** A customer swears she was charged twice. Investigation: the network blipped right after her order was sent, the producer never got its acknowledgment, so it retried. Kafka stored both. The consumer processed both. Nothing is broken; this is the system working as designed.

**Kafka concept:** Delivery semantics (at-least-once); the log is immutable and append-only; idempotent consumers; per-key ordering.

### SURPRISE 3: The Risk Service Falls Behind

**The surprise:** Over the following weeks the risk service develops a problem: each risk check now takes 50 milliseconds instead of 5. Its consumer group lag, the gap between the end of the log and the group's current offset, starts at hundreds and climbs into the tens of thousands. Notifications is fine. Risk decisions are being made on data that is minutes old.

### SURPRISE 4: End-of-Day Reconciliation

**The surprise:** At 4:00 PM, finance needs a complete settlement report of every trade today. Bad news: the analytics consumer group crashed at 10:00 AM and nobody noticed until now. Six hours of aggregation are missing.

**Kafka concept:** Delivery semantics (at-least-once); the log is immutable and append-only; idempotent consumers; per-key ordering.
