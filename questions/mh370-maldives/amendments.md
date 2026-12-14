# Amendments

Changes after the lock, dated, each with its reason, written before the changed part runs.

## 2026-12-14: a layout fix to the timing table (not a change of method)

The Part A program stopped on its first read of `analysis/inmarsat_tables.tsv`, before computing anything: the
24 ground and in-flight rows had one empty field too many, so each BTO value sat one column to the right of where
the header puts it. The extra empty field was removed. Every number in the file is unchanged (all numbers compared
in order, before and after), and `protocol.md` is unchanged. Written before Part A was run.
