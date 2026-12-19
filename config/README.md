# Profile settings

Copy the example to `.gaos/profile.json` (or run setup). It is private by default and excluded from Git. Change it at any time.

- Empty lists mean no preference specified, **not** permission to target everyone. Explicit exclusions take precedence.
- `null` means no numeric preference set; an agent should clarify if needed. It must not silently make up pricing or revenue targets.
- Ordered geography and industry lists represent priority, not hard-coded countries or sectors.
- All monetary amounts use the configured currency. Changing the currency code does not convert numerical amounts; review and update your pricing and goals accordingly. Revenue values are targets, not guarantees.
- Lead scoring weights must total 100. A threshold may be left unset. Scores are comparative evidence scores, not conversion probabilities.
- Tools are descriptions only. Enter no secrets; connect accounts separately via official mechanisms.
- Follow-ups are configurable; opt-outs and platform rules take precedence.
- Commercial settings may be amended by editing this file. Review permissions and approval gates are distinct from targeting preferences.
