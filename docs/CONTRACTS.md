# Contracts between Person A and Person B

Agreed before Checkpoint 1. Changed only by both partners together, with the
change recorded in `docs/DECISIONS.md`.

1. **One way to create applications.** Person B owns
   `create_application(user, fields, source, batch_id)`. Person A calls it
   from bulk capture, Quick Add, CSV import, and listing Save. It is
   idempotent: the same `batch_id` submitted twice creates nothing new.
2. **Only OfferCheck computes risk.** Person A never calculates or edits a
   verdict. Capture and Discover display the badge from Person B's result.
3. **A saved listing carries fixed fields.** Company, role, deadline, source,
   source URL, listing ID. Person A guarantees these and their freshness;
   tracker and Today rely on them.
4. **Today reads, never writes, other modules' data.** Person B's queue reads
   deadlines, stages, and verification state. Actions call the owning service.
5. **Schema, rules, and privacy need both signatures.** Whoever proposes the
   change writes it with a rollback or evaluation note; the other approves.
