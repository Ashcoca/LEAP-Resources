# Refactoring To-Do List: `CheckoutProcessor`

Work through this list from top to bottom. Each task says **what** to change and
**how you'll know it's done**. It doesn't say how to write the code; that part is yours.

**Time budget:** about 45 minutes after the 10-minute diagnosis.

## Ground rules

- [ ] Run `./run.sh test` before you start. All 7 tests must pass.
- [ ] Run the tests again after **every** task. If one goes red, undo your last change and try a smaller step.
- [ ] Don't change the three pricing results: **$108.00**, **$97.20**, **$216.00**.
- [ ] Commit after each green task. Name the principle in the message (for example, `OCP: ...`).
- [ ] No frameworks or libraries. Plain Java only.

---

## Task 0: Diagnose before you touch anything (10 min)

- [ ] Read `CheckoutProcessor.java` from top to bottom, including the two small types above the class.
- [ ] List every problem you find. Tag each with one of: `SRP`, `OCP`, `LSP`, `ISP`, `DIP`, `EXTENSIBILITY`, `SCALABILITY`, `ERROR-HANDLING`.
- [ ] For each problem, write one sentence on what it will cost the business or the team.
- [ ] Read the two `KNOWN_BUG` tests and explain, in your own words, what goes wrong for the customer in each case.

**Done when:** you have at least 10 tagged problems, and every category has at least one.

---

## Task 1: Get rid of the customer-type strings (EXTENSIBILITY, OCP)

- [ ] Replace the `"REGULAR"` / `"PREMIUM"` / `"VIP"` strings with a type the compiler can check.
- [ ] Remove the `if/else` chain that picks the discount.
- [ ] Give each discount rate a name instead of a bare number.

**Done when:** a typo in a customer type no longer compiles, and there's no `if` or `switch` on the customer type left in the checkout code.

**Think about:** what does adding a fourth tier require after your change? Is that acceptable?

---

## Task 2: Pull pricing out and fix the money type (SRP, EXTENSIBILITY)

- [ ] Move the discount-and-tax calculation into its own class with one job.
- [ ] Stop using `double` for money. Use a type that holds exact cents.
- [ ] Replace the magic `1.08` with a named tax rate.
- [ ] Round once, at the end, the same way the legacy code does.

**Done when:** the checkout method no longer does any arithmetic itself, and the three pricing tests still pass.

---

## Task 3: Replace the payment `if/else` chain (OCP, SRP)

- [ ] Define one abstraction that every payment method implements.
- [ ] Move credit card and PayPal into their own classes, each with its own validation.
- [ ] Have checkout find the right payment method without an `if/else` or `switch` on the payment type.
- [ ] Stop printing the full card number. Show only the last four digits.

**Done when:** you could add a `GIFT_CARD` payment method by writing one new class and registering it, without editing the checkout code.

---

## Task 4: Get rid of the static order list and counter (DIP, SCALABILITY, EXTENSIBILITY)

- [ ] Remove `public static List<String> orders` and `public static int nextId`.
- [ ] Put order storage behind an interface, so it could later be swapped for a database.
- [ ] Store orders as a proper type, not as `"1,ada@example.com,108.0"` strings.
- [ ] Make storage and ID generation safe when many threads check out at once, **without** a global lock.

**Done when:** there are no `static` mutable fields left, tests no longer need to reset global state by hand, and two checkouts can never get the same order ID.

---

## Task 5: Fix the notifier interface (ISP, LSP, DIP)

- [ ] Shrink the notification interface so implementations only promise what they can actually do.
- [ ] Make sure no implementation throws `UnsupportedOperationException` from an interface method.
- [ ] Stop swallowing `InterruptedException`. Handle it so the interrupt isn't lost.

**Done when:** every implementation of your notification interface can do everything the interface promises.

---

## Task 6: Inject dependencies through the constructor (DIP, SRP)

- [ ] Make the checkout class receive everything it depends on (pricing, payment methods, order storage, email) through its constructor.
- [ ] Remove every `new` of a collaborator from inside the checkout class.
- [ ] Create one place, such as a `main` method, that builds the concrete objects and wires them together.
- [ ] Leave the checkout class with one job: running the steps in the right order.

**Done when:** a test can pass in a fake email sender, for example one that always fails, without changing any production code.

---

## Task 7: Replace `-1` with real errors (ERROR-HANDLING)

- [ ] Stop returning `-1`. On success, return something meaningful about the order.
- [ ] Create a small set of exception types, so callers can tell **invalid input**, **payment declined** and **unsupported payment method** apart.
- [ ] Remove the `catch (Exception e)` that hides every failure, including real bugs.
- [ ] Update the two tests that expect `-1` so they expect the specific exceptions instead.

**Done when:** nothing returns `-1`, there's no blanket `catch (Exception)`, and each failure case has its own exception type.

---

## Task 8: Validate input and fix the two known bugs (ERROR-HANDLING)

- [ ] Group the five checkout parameters into one object that refuses to be created with invalid data.
- [ ] Reject zero and negative amounts **before** anything is charged.
- [ ] Reject an invalid email address **before** anything is charged.
- [ ] Make sure a mail-server failure **after** a successful charge doesn't make a paid order look like a failure. Log it instead.
- [ ] For each `KNOWN_BUG` test: rewrite it to expect the correct behavior, watch it fail, then make it pass.

**Done when:** both `KNOWN_BUG` tests have been rewritten to expect the correct behavior, and they pass.

---

## Final checklist

Before you call it done, every box below should be ticked.

- [ ] All pricing tests still produce $108.00, $97.20 and $216.00.
- [ ] Both known bugs are fixed, and their tests say so.
- [ ] No method returns `-1`.
- [ ] No `static` mutable fields.
- [ ] No `synchronized` on the checkout method.
- [ ] No `if/else` or `switch` on payment type or customer type strings.
- [ ] No interface method that an implementation can't honor.
- [ ] No `catch (Exception e)` that hides errors.
- [ ] Full card numbers never appear in output.
- [ ] A new payment method needs zero edits to the checkout class.
- [ ] You can explain, for each change, which principle it applies and why.
