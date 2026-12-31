# lungdoc.us domain cutover runbook (WordPress -> Framer)

## Status
- [x] Worktree/branch `docs/cutover-runbook` created, draft PR opened
- [ ] 1. DNS inventory (keep/change per record)
- [ ] 2. Old-URL inventory + redirect map (`docs/redirect-map.csv`)
- [ ] 3. Timed runbook T-48h -> T+30d
- [ ] 4. Rollback plan with exact old record values
- [ ] 5. `scripts/verify-cutover.sh`

Data and helper scripts live in `scripts/` (collection helpers) and `docs/` (CSV outputs). Resume from the first unchecked item.
